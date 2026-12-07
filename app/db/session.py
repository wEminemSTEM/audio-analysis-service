from functools import lru_cache

from sqlalchemy import Engine, create_engine

from app.core.config import get_settings


@lru_cache
def get_engine() -> Engine:
    """Return one shared Engine instance (cached so engine is created once)."""
    settings = get_settings()
    # pool_pre_ping: test pooled connections before reuse, so a Postgres restart
    # (docker compose down/up) doesn't cause a stale-connection error
    engine = create_engine(settings.database_url, pool_pre_ping=True)
    return engine
