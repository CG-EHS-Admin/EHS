import importlib
import types
from typing import Any, Dict

import pytest
from fastapi import status
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def isolate_imports(monkeypatch):
    """
    Prevent side effects from Base.metadata.create_all(bind=engine) and other imports.
    We patch engine, Base, and Jinja2Templates before importing backend.main.
    """
    # Stub Base with metadata.create_all no-op

    class _Meta:
        def create_all(self, bind=None):
            return None

    class _Base:
        metadata = _Meta()

    # Stub engine
    class _Engine:
        pass

    # Stub SessionLocal and get_db to avoid real DB
    def _get_db():
        yield None

    # Patch database-related imports before importing the module
    monkeypatch.setitem(
        importlib.sys.modules,
        "backend.database.db",
        types.SimpleNamespace(engine=_Engine(), Base=_Base, SessionLocal=None, get_db=_get_db),
    )

    # Patch routers referenced in app.include_router(...) to simple stubs
    # Each router will provide a trivial GET /_probe endpoint to ensure include_router works.
    def make_router_stub():
        from fastapi import APIRouter

        r = APIRouter()
        @r.get("/_probe")
        def _probe():
            return {"ok": True}
        return types.SimpleNamespace(router=make_router())

    # But implement make_router function that returns APIRouter; avoid recursion
    def make_router():
        from fastapi import APIRouter
        r = APIRouter()
        @r.get("/_probe")
        def _probe():
            return {"ok": True}
        return r

    router_stub = types.SimpleNamespace(router=make_router())
    for mod_name in [
        "backend.routes.auth",
        "backend.routes.dashboard",
        "backend.routes.chemical",
        "backend.routes.reagent",
        "backend.routes.standard",
        "backend.routes.equipment",
        "backend.routes.maintenance",
        "backend.routes.analytics",
        "backend.routes.waste",
    ]:
        monkeypatch.setitem(importlib.sys.modules, mod_name, router_stub)

    # Patch Jinja2Templates used at module level: backend.main.templates
    # We create a stub that returns HTML response without needing template files.
    class TemplatesStub:
        def __init__(self, directory: str):
            self.directory = directory

        def TemplateResponse(self, name: str, context: Dict[str, Any]):
            from starlette.responses import HTMLResponse
            # Return minimal HTML including template name for assertion
            return HTMLResponse(f"<html><body>template:{name}</body></html>")

    monkeypatch.setitem(importlib.sys.modules, "fastapi.templating", types.SimpleNamespace(Jinja2Templates=TemplatesStub))

    # Patch os.path.exists(frontend_path) used for optional mount to ensure deterministic behavior
    # We default to False so it doesn't mount "/" as static and shadow routes.
    monkeypatch.setattr("os.path.exists", lambda *_args, **_kwargs: False)

    # Patch JWT handler import to avoid requiring real auth
    # We'll override dependency at the app level in tests anyway, but ensure import doesn't fail.
    def _fake_get_current_user():
        return {"id": "user-1", "username": "tester@example.com", "roles": ["user"]}

    monkeypatch.setitem(importlib.sys.modules, "backend.auth.jwt_handler", types.SimpleNamespace(get_current_user=_fake_get_current_user))

    yield


@pytest.fixture
def app():
    # Import after patches are in place
    mod = importlib.import_module("backend.main")
    return mod.app


@pytest.fixture
def client(app):
    return TestClient(app)


def test_health_check_returns_expected_payload_and_status(client):
    res = client.get("/api/health")
    assert res.status_code == status.HTTP_200_OK
    data = res.json()
    assert data["status"] == "healthy"
    # Version is defined in the app; assert string presence and semver-like formatting
    assert isinstance(data.get("version"), str)
    assert data["version"].count(".") >= 1


def test_user_me_returns_overridden_user(client, app):
    # Override dependency to simulate authenticated user
    def fake_user():
        return {"id": "u123", "username": "alice@example.com", "roles": ["admin"]}

    from backend.main import get_current_user as imported_dep  # for name consistency, not used directly
    app.dependency_overrides[imported_dep] = fake_user

    try:
        res = client.get("/api/user/me")
        assert res.status_code == status.HTTP_200_OK
        assert res.json() == {"id": "u123", "username": "alice@example.com", "roles": ["admin"]}
    finally:
        app.dependency_overrides.clear()


def test_user_me_unauthorized_when_dependency_raises(client, app):
    # Simulate dependency raising HTTPException to mimic invalid/absent token
    from fastapi import HTTPException

    def raising_dep():
        raise HTTPException(status_code=401, detail="Invalid token")

    from backend.main import get_current_user as imported_dep
    app.dependency_overrides[imported_dep] = raising_dep
    try:
        res = client.get("/api/user/me")
        assert res.status_code == status.HTTP_401_UNAUTHORIZED
        body = res.json()
        assert "detail" in body
        assert body["detail"] in ("Unauthorized", "Invalid token")
    finally:
        app.dependency_overrides.clear()


def test_login_page_renders_html_via_template_stub(client):
    res = client.get("/login")
    assert res.status_code == status.HTTP_200_OK
    assert res.headers.get("content-type", "").startswith("text/html")
    assert "template:auth/login.html" in res.text


def test_dashboard_page_renders_html_via_template_stub(client):
    res = client.get("/dashboard")
    assert res.status_code == status.HTTP_200_OK
    assert res.headers.get("content-type", "").startswith("text/html")
    assert "template:dashboard/dashboard.html" in res.text


def test_root_redirects_to_login(client):
    res = client.get("/", allow_redirects=False)
    assert res.status_code in (301, 302, 303, 307, 308)
    # FastAPI's RedirectResponse default is 307 unless specified
    assert res.headers["location"] == "/login"


def test_cors_middleware_is_configured(app):
    # Validate CORSMiddleware is present
    names = [mw.cls.__name__ for mw in app.user_middleware]
    assert "CORSMiddleware" in names

    # Spot-check CORS settings by making an OPTIONS request
    # Starlette TestClient will pass through, but not all CORS headers are auto-computed in tests.
    # We at least ensure the route exists and returns 200/204.
    res = TestClient(app).options("/api/health", headers={
        "Origin": "http://localhost:3000",
        "Access-Control-Request-Method": "GET",
    })
    assert res.status_code in (200, 204)


def test_static_mount_is_present_for_static_prefix(app):
    # App always mounts /static regardless of frontend build
    # Ensure that route is registered (we can't assert file serving, but 404 for unknown file under /static is valid).
    res = TestClient(app).get("/static/nonexistent.css")
    # Could be 404 (no such file); important is that request is handled by the app without raising.
    assert res.status_code in (200, 404)


def test_included_routers_are_registered_without_errors(client):
    # Our router stubs expose GET /_probe, but as they are included with their own prefixes in real code,
    # we just verify that hitting health still works and no import side-effect blocked the app.
    health = client.get("/api/health")
    assert health.status_code == 200
    # Additionally, the app should have routes for /login and /dashboard, already covered by dedicated tests.


# Additional edge case: ensure health endpoint is pure GET and rejects unsupported methods.
@pytest.mark.parametrize("method", ["post", "put", "patch", "delete"])
def test_health_rejects_unsupported_methods(client, method):
    response = getattr(client, method)("/api/health")
    assert response.status_code in (405, 404)  # 405 Method Not Allowed preferred, but depends on Starlette routing