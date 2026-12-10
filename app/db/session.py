from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings


@lru_cache
def get_engine() -> Engine:
    """Return one shared Engine instance (cached so engine is created once)."""
    settings = get_settings()
    # pool_pre_ping: test pooled connections before reuse, so a Postgres restart
    # (docker compose down/up) doesn't cause a stale-connection error.
    engine = create_engine(
        settings.database_url,
        pool_pre_ping=True,
        # Default timeout is minutes long per address (localhost has 2).
        # Shortened connect timeout to 5 secs.
        connect_args={"connect_timeout": 5},
    )
    return engine


@lru_cache
def get_sessionmaker() -> sessionmaker[Session]:
    """Return one shared Sessionmaker instance (cached so sessionmaker is created once)."""
    # expire_on_commit: When True, data returned is reloaded via the database
    # after commit which raises a DetachedInstanceError if session is closed.
    return sessionmaker(bind=get_engine(), expire_on_commit=False)


def get_db() -> Iterator[Session]:
    """Yield a request-scoped Session and close it once request is done."""
    SessionLocal = get_sessionmaker()
    with SessionLocal() as session:
        yield session
