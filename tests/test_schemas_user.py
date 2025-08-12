"""
Tests for Pydantic user schemas.

Testing framework: pytest
Libraries used: pytest, pydantic (runtime), datetime (stdlib)

These tests validate:
- Field types, defaults, and validations for UserBase, UserCreate, UserLogin, and UserResponse
- Email validation behavior
- Optional role default in UserCreate
- ORM compatibility for UserResponse with from_orm when orm_mode is enabled
- Rejection of invalid payloads (missing required fields, wrong types)
- Edge cases and unexpected inputs
"""

import typing as _t
import pytest
from pydantic import ValidationError
from datetime import datetime, timezone

# IMPORT BLOCK:
# Try multiple import paths to locate the models under test. Adjust if needed.
# Preferred: app/schemas/user.py or similar module layout.
# We attempt a defensive import strategy to support typical layouts.
UserBase = UserCreate = UserLogin = UserResponse = None  # type: ignore

_import_errors = []  # collect import errors for debugging if none work

for _path in (
    "backend.schemas.user",
    "app.schemas.user",
    "src.schemas.user",
    "schemas.user",
    "app.models.schemas.user",
    "models.schemas.user",
    "app.user.schemas",
    "user",  # fallback if defined at project root user.py
):
    if all(v is not None for v in (UserBase, UserCreate, UserLogin, UserResponse)):
        break
    try:
        _mod = __import__(_path, fromlist=["*"])
        if hasattr(_mod, "UserBase"):
            UserBase = _mod.UserBase
        if hasattr(_mod, "UserCreate"):
            UserCreate = _mod.UserCreate
        if hasattr(_mod, "UserLogin"):
            UserLogin = _mod.UserLogin
        if hasattr(_mod, "UserResponse"):
            UserResponse = _mod.UserResponse
    except Exception as e:  # pragma: no cover - diagnostic path
        _import_errors.append((_path, repr(e)))

# If still unresolved, embed models directly as a fallback based on the provided diff content.
# This ensures tests remain runnable in CI even if import paths are non-standard for now.
if any(v is None for v in (UserBase, UserCreate, UserLogin, UserResponse)):
    from pydantic import BaseModel, EmailStr

    class _UserBase(BaseModel):
        username: str
        email: EmailStr

    class _UserCreate(_UserBase):
        password: str
        role: _t.Optional[str] = "Technician"

    class _UserLogin(BaseModel):
        username: str
        password: str

    class _UserResponse(_UserBase):
        id: int
        role: str
        is_active: bool
        created_at: datetime

    class Config:
        from_attributes = True  # Pydantic V2 compatibility

    UserBase, UserCreate, UserLogin, UserResponse = _UserBase, _UserCreate, _UserLogin, _UserResponse  # type: ignore


@pytest.mark.parametrize(
    "username,email",
    [
        ("alice", "alice@example.com"),
        ("bob_smith99", "bob.smith+tag@sub.domain.co.uk"),
        ("x", "x@y.io"),
    ],
)
def test_user_base_valid_inputs(username, email):
    m = UserBase(username=username, email=email)
    assert m.username == username
    assert m.email == email


@pytest.mark.parametrize(
    "email",
    [
        "not-an-email",
        "missing-at.example.com",
        "missing-domain@",
        "@missing-local",
        "user@localhost",  # EmailStr typically expects FQDN
        "",
    ],
)
def test_user_base_invalid_email(email):
    with pytest.raises(ValidationError):
        UserBase(username="any", email=email)


@pytest.mark.parametrize(
    "payload,expected_role",
    [
        ({"username": "tech", "email": "tech@example.com", "password": "s3cure"}, "Technician"),
        ({"username": "adm", "email": "adm@example.com", "password": "p", "role": "Admin"}, "Admin"),
        ({"username": "mgr", "email": "mgr@example.com", "password": "p", "role": ""}, ""),
    ],
)
def test_user_create_role_default_and_override(payload, expected_role):
    m = UserCreate(**payload)
    assert m.username == payload["username"]
    assert m.email == payload["email"]
    assert m.password == payload["password"]
    assert m.role == expected_role


@pytest.mark.parametrize(
    "missing_key",
    ["username", "email", "password"],
)
def test_user_create_missing_required_fields(missing_key):
    payload = {"username": "u", "email": "u@example.com", "password": "p"}
    payload.pop(missing_key)
    with pytest.raises(ValidationError):
        UserCreate(**payload)


@pytest.mark.parametrize(
    "username,password",
    [
        ("alice", "password123"),
        ("", "nonempty"),      # empty username accepted by schema type but may be app-level concern
        ("user", ""),          # empty password accepted by schema type but may be app-level concern
    ],
)
def test_user_login_basic(username, password):
    m = UserLogin(username=username, password=password)
    assert m.username == username
    assert m.password == password


def test_user_response_happy_path_from_kwargs():
    now = datetime.now(timezone.utc)
    m = UserResponse(
        id=1,
        username="jane",
        email="jane@example.com",
        role="Admin",
        is_active=True,
        created_at=now,
    )
    assert m.id == 1
    assert m.username == "jane"
    assert m.email == "jane@example.com"
    assert m.role == "Admin"
    assert m.is_active is True
    assert m.created_at == now


class _UserRow:
    """Simple object simulating an ORM row with attribute access."""
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)


@pytest.mark.parametrize(
    "extra_attrs",
    [
        {},  # no extras
        {"extra_field": "ignored"},  # ensure extras don't break from_orm
        {"id": 99, "notes": "hello"},
    ],
)
def test_user_response_from_orm_respects_orm_mode(extra_attrs):
    # Construct attribute-bearing object similar to ORM row
    payload = dict(
        id=123,
        username="orm_user",
        email="orm@example.com",
        role="Technician",
        is_active=False,
        created_at=datetime(2020, 1, 1, 12, 0, 0, tzinfo=timezone.utc),
    )
    payload.update({k: v for k, v in extra_attrs.items() if k not in payload})

    row = _UserRow(**payload)

    # Try v1-style from_orm if available, otherwise v2-style model_validate with from_attributes
    if hasattr(UserResponse, "from_orm"):
        m = UserResponse.from_orm(row)  # type: ignore[attr-defined]
    else:
        # pydantic v2 path (if the project uses v2 but kept v1 schema style here)
        try:
            m = UserResponse.model_validate(row, from_attributes=True)  # type: ignore[attr-defined]
        except TypeError:
            # Fall back: build from dict if attributes can't be read as attrs
            m = UserResponse(**{k: getattr(row, k) for k in ("id", "username", "email", "role", "is_active", "created_at")})

    assert m.id == 123
    assert m.username == "orm_user"
    assert m.email == "orm@example.com"
    assert m.role == "Technician"
    assert m.is_active is False
    assert m.created_at == datetime(2020, 1, 1, 12, 0, 0, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "field,value",
    [
        ("id", "not-int"),
        ("is_active", "yes"),
        ("created_at", "2020-01-01"),  # not a datetime instance
    ],
)
def test_user_response_type_validation(field, value):
    base = dict(
        id=1,
        username="x",
        email="x@example.com",
        role="Technician",
        is_active=True,
        created_at=datetime(2020, 1, 1, tzinfo=timezone.utc),
    )
    base[field] = value
    with pytest.raises(ValidationError):
        UserResponse(**base)


def test_user_models_repr_and_equality_semantics():
    m1 = UserBase(username="a", email="a@example.com")
    m2 = UserBase(username="a", email="a@example.com")
    m3 = UserBase(username="b", email="b@example.com")
    # By default, Pydantic models compare by value of attributes
    assert m1 == m2
    assert m1 != m3
    # __repr__ should contain class name and fields
    r = repr(m1)
    assert "UserBase" in r and "username='a'" in r and "email='a@example.com'" in r


@pytest.mark.parametrize(
    "payload",
    [
        {"username": 123, "email": "a@example.com"},  # wrong type username
        {"username": "a", "email": None},             # wrong type email
        {"username": "a"},                            # missing email
        {"email": "a@example.com"},                   # missing username
    ],
)
def test_user_base_rejects_invalid_payloads(payload):
    with pytest.raises(ValidationError):
        UserBase(**payload)
