import os

# app.config.settings validates the environment at import time
for name in ("DB_USER", "DB_PASSWORD", "DB_NAME", "DB_HOST"):
    os.environ.setdefault(name, "test")

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402

from app.config.db import get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models.base import SCHEMA, Base  # noqa: E402


@pytest.fixture
def client():
    """App on an in-memory SQLite, the real database is never touched."""
    engine = create_engine(
        "sqlite://",
        poolclass=StaticPool,
        connect_args={"check_same_thread": False},
        execution_options={"schema_translate_map": {SCHEMA: None}},
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, expire_on_commit=False)

    def override_get_db():
        with session_factory() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
