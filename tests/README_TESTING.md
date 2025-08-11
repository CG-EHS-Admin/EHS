This test suite uses:
- Framework: pytest
- FastAPI testing utilities: TestClient from fastapi.testclient

Tests target the auth routes under /api/auth, covering happy paths and edge cases:
- POST /api/auth/register: success, username conflict, email conflict, explicit role, validation errors (422)
- POST /api/auth/login: success, user not found, password mismatch, validation errors (422)

Dependencies such as the DB session and JWT handlers are overridden with in-memory fakes and monkeypatched functions for isolation and determinism.