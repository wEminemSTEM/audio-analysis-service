from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from app.db.init_db import init_db
from app.db.session import get_sessionmaker
from app.main import create_app


@pytest.fixture
def client() -> TestClient:
    """A test client that sends requests to the app in memory (no server needed)."""
    return TestClient(create_app())


@pytest.fixture
def db_session() -> Iterator[Session]:
    """A test session that connects to the db.

    Fails if Postgres is not running. Rolls back any changes made to db when test ends
    """
    try:
        init_db()
    except OperationalError:
        pytest.fail("Postgres isn't reachable: run docker compose up -d", pytrace=False)

    SessionLocal = get_sessionmaker()

    with SessionLocal() as session:
        yield session
        session.rollback()
