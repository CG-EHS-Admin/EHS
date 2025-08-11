import os
import importlib

import pytest
from fastapi.testclient import TestClient

# Ensure a safe test database URL before importing the app module that creates tables.
# This helps avoid connecting to production or unavailable DBs.
os.environ.setdefault("DATABASE_URL", "sqlite:///./test.db")

# Because the code to test resides in tests/conftest.py per provided context,
# importing from tests.conftest is unconventional (pytest uses conftest for fixtures),
# but we can still import it as a module to access the FastAPI app if it truly defines it.
#
# To avoid pytest auto-loading conflicts, we import it explicitly as a module via importlib.
# If the project's actual app module is different (e.g., backend/main.py), adjust the import path accordingly.

def _import_app_module():
    """
    Import the module containing the FastAPI 'app'.
    The provided snippet shows the code appears in tests/conftest.py, which is atypical.
    We try to import tests.conftest as a regular module. If this fails due to pytest's special handling,
    we fall back to importing as a package resource via importlib machinery.
    """
    try:
        mod = importlib.import_module("tests.conftest")
    except Exception as e:
        # As a fallback, try importing 'conftest' at repo root if tests package isn't treated as a package.
        try:
            mod = importlib.import_module("conftest")
        except Exception:
            raise e from None
    return mod

@pytest.fixture(scope="session")
def app_module():
    # Prepare directories expected by the module under test (already created by changeScript)
    # Reload the module to ensure environment changes are picked up in case of prior imports.
    mod = _import_app_module()
    importlib.reload(mod)
    return mod

@pytest.fixture
def app(app_module):
    # Provide a FastAPI app instance from the module
    assert hasattr(app_module, "app"), "Expected 'app' in module under test"
    return app_module.app

@pytest.fixture
def client(app):
    # Override get_current_user dependency with a stable fake user for tests when needed.
    # We'll add the override per-test to avoid leaking state between tests.
    with TestClient(app) as c:
        yield c

def test_health_check_returns_expected_payload_and_status(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body.get("status") == "healthy"
    assert body.get("version") == "1.0.0"
    # Ensure no extra unexpected keys (the route is pure and predictable)
    assert set(body.keys()) == {"status", "version"}

def test_root_redirects_to_login_with_307_or_302(client):
    # FastAPI RedirectResponse defaults to 307 unless otherwise specified,
    # but implementations may vary. Accept common redirect codes.
    res = client.get("/", allow_redirects=False)
    assert res.status_code in (302, 307, 308)
    # Location header should be /login
    assert res.headers.get("location") == "/login"

def test_login_page_renders_html_when_templates_exist(client):
    # With stub templates created in changeScript, verify it renders HTML.
    res = client.get("/login")
    assert res.status_code == 200
    assert "text/html" in res.headers.get("content-type", "")
    assert "Login" in res.text

def test_dashboard_page_renders_html_when_templates_exist(client):
    res = client.get("/dashboard")
    assert res.status_code == 200
    assert "text/html" in res.headers.get("content-type", "")
    assert "Dashboard" in res.text

def test_user_me_requires_auth_and_returns_fake_user_when_overridden(app):
    # Import the real dependency function so we can override it cleanly
    # The provided code depends on: from backend.auth.jwt_handler import get_current_user
    # We attempt import; if path differs in the repo, adjust accordingly.
    try:
        from backend.auth.jwt_handler import get_current_user
    except Exception:
        # If import fails (path differs), skip this test gracefully with a clear message.
        pytest.skip("backend.auth.jwt_handler.get_current_user not present; cannot test /api/user/me here")

    # Prepare a fake current user payload
    fake_user = {"id": "test-user-id", "name": "Test User", "roles": ["tester"]}

    # Override dependency for the duration of this test
    app.dependency_overrides[get_current_user] = lambda: fake_user
    try:
        with TestClient(app) as c:
            res = c.get("/api/user/me")
            assert res.status_code == 200
            assert res.json() == fake_user
    finally:
        app.dependency_overrides.pop(get_current_user, None)

@pytest.mark.parametrize(
    "origin,expected",
    [
        ("http://localhost", True),
        ("http://localhost:3000", True),
        ("http://localhost:8000", True),
        # The app includes "*" in allow_origins, so many origins might be allowed.
        ("http://example.com", True),
    ],
)
def test_cors_preflight_allows_expected_origins(client, origin, expected):
    # Simulate a CORS preflight request to a known route
    headers = {
        "Origin": origin,
        "Access-Control-Request-Method": "GET",
    }
    res = client.options("/api/health", headers=headers)
    # Starlette/FASTAPI CORS middleware returns 200 for preflight when allowed
    if expected:
        assert res.status_code == 200
        assert res.headers.get("access-control-allow-origin") in (origin, "*")
    else:
        # If not expected to be allowed, it may return 200 without CORS headers or 400/403 depending on middleware version
        assert res.headers.get("access-control-allow-origin") is None

def test_static_mount_responds_404_when_asset_missing(client):
    # Mounted at /static; request a non-existent file and expect 404
    res = client.get("/static/does-not-exist.css")
    assert res.status_code == 404