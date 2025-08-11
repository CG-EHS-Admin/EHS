# NOTE: Testing Library and Framework
# Using pytest for unit tests with SQLAlchemy and an in-memory SQLite database.

from datetime import datetime, timedelta

import pytest
from sqlalchemy import create_engine, inspect, Integer as SAInteger, String as SAString, Boolean as SABoolean, DateTime as SADateTime
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

# Import Base and the User model from the application
from backend.database.db import Base
from backend.models.user import User


@pytest.fixture(scope="function")
def engine():
    # Use in-memory SQLite for isolation and speed
    eng = create_engine("sqlite:///:memory:", echo=False)
    # Create only the users table for focused testing
    Base.metadata.create_all(bind=eng, tables=[User.__table__])
    try:
        yield eng
    finally:
        Base.metadata.drop_all(bind=eng, tables=[User.__table__])


@pytest.fixture(scope="function")
def db_session(engine):
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        # Ensure test isolation
        session.rollback()
        session.close()


def _make_user(username="alice", email="alice@example.com", hashed_password="hashed_pw", **overrides):
    data = {
        "username": username,
        "email": email,
        "hashed_password": hashed_password,
    }
    data.update(overrides)
    return User(**data)


class TestUserModelSchema:
    def test_table_name_is_users(self):
        assert getattr(User, "__tablename__", None) == "users"

    def test_columns_exist_with_expected_types(self):
        cols = User.__table__.columns
        col_names = {c.name for c in cols}
        expected = {"id", "username", "email", "hashed_password", "role", "is_active", "created_at"}
        assert expected.issubset(col_names)

        assert isinstance(cols["id"].type, SAInteger)
        assert isinstance(cols["username"].type, SAString)
        assert isinstance(cols["email"].type, SAString)
        assert isinstance(cols["hashed_password"].type, SAString)
        assert isinstance(cols["role"].type, SAString)
        assert isinstance(cols["is_active"].type, SABoolean)
        assert isinstance(cols["created_at"].type, SADateTime)

    def test_not_null_constraints_declared(self):
        cols = User.__table__.columns
        assert cols["username"].nullable is False
        assert cols["email"].nullable is False
        assert cols["hashed_password"].nullable is False

    def test_unique_constraints_declared(self):
        cols = User.__table__.columns
        assert cols["username"].unique is True
        assert cols["email"].unique is True

    def test_indexes_declared_on_table_object(self):
        # Verify SQLAlchemy Index objects on the Table (from index=True)
        declared_indexes = User.__table__.indexes
        index_cols = [tuple(col.name for col in idx.columns) for idx in declared_indexes]
        # Accept either single-column or composite indexes that include these columns
        assert any(t == ("username",) or "username" in t for t in index_cols)
        assert any(t == ("email",) or "email" in t for t in index_cols)


class TestUserModelBehavior:
    def test_defaults_on_insert(self, db_session):
        u = _make_user(username="techie", email="t@example.com")
        db_session.add(u)
        db_session.commit()
        db_session.refresh(u)

        assert u.role == "Technician"
        assert u.is_active is True
        assert isinstance(u.created_at, datetime)

        # created_at should be close to "now" and timezone-naive (datetime.utcnow)
        delta = datetime.utcnow() - u.created_at
        assert timedelta(seconds=-5) < delta < timedelta(seconds=5)
        assert u.created_at.tzinfo is None  # naive

    def test_id_autoincrements(self, db_session):
        u1 = _make_user(username="u1", email="u1@example.com")
        u2 = _make_user(username="u2", email="u2@example.com")
        db_session.add_all([u1, u2])
        db_session.commit()
        assert isinstance(u1.id, int) and isinstance(u2.id, int)
        assert u2.id == u1.id + 1

    def test_unique_username_enforced(self, db_session):
        u1 = _make_user(username="duplicate", email="dup1@example.com")
        db_session.add(u1)
        db_session.commit()

        u2 = _make_user(username="duplicate", email="dup2@example.com")
        db_session.add(u2)
        with pytest.raises(IntegrityError):
            db_session.commit()
        db_session.rollback()

    def test_unique_email_enforced(self, db_session):
        u1 = _make_user(username="emailA", email="same@example.com")
        db_session.add(u1)
        db_session.commit()

        u2 = _make_user(username="emailB", email="same@example.com")
        db_session.add(u2)
        with pytest.raises(IntegrityError):
            db_session.commit()
        db_session.rollback()

    @pytest.mark.parametrize(
        "field, value",
        [
            ("username", None),
            ("email", None),
            ("hashed_password", None),
        ],
    )
    def test_non_null_constraints_enforced(self, db_session, field, value):
        kwargs = {"username": "ok", "email": "ok@example.com", "hashed_password": "pw"}
        kwargs[field] = value
        u = User(**kwargs)
        db_session.add(u)
        with pytest.raises(IntegrityError):
            db_session.commit()
        db_session.rollback()

    def test_can_override_role_and_is_active(self, db_session):
        u = _make_user(username="custom", email="custom@example.com", role="Admin", is_active=False)
        db_session.add(u)
        db_session.commit()
        db_session.refresh(u)
        assert u.role == "Admin"
        assert u.is_active is False

    def test_persists_and_reads_back(self, db_session):
        original = dict(
            username="persist",
            email="persist@example.com",
            hashed_password="hpw",
            role="Technician",
            is_active=True,
        )
        u = _make_user(**original)
        db_session.add(u)
        db_session.commit()
        fetched = db_session.query(User).filter_by(username="persist").one()
        assert fetched.email == original["email"]
        assert fetched.hashed_password == original["hashed_password"]
        assert fetched.role == original["role"]
        assert fetched.is_active == original["is_active"]


class TestDatabaseIntrospection:
    def test_indexes_and_unique_constraints_present_in_db(self, engine):
        inspector = inspect(engine)

        # Non-unique indexes
        idx = inspector.get_indexes("users")
        idx_cols = [tuple(i.get("column_names", []) or []) for i in idx]

        # Unique constraints (single-column uniques should be reported here for SQLite)
        uniques = inspector.get_unique_constraints("users")
        unique_cols = [tuple(u.get("column_names", []) or []) for u in uniques]

        # For each of username and email, either an index or a unique constraint should exist
        def has_for(col):
            return any((col,) == t or col in t for t in idx_cols) or any((col,) == t or col in t for t in unique_cols)

        assert has_for("username"), f"Expected index or unique constraint for 'username'. Got indexes={idx_cols}, uniques={unique_cols}"
        assert has_for("email"), f"Expected index or unique constraint for 'email'. Got indexes={idx_cols}, uniques={unique_cols}"