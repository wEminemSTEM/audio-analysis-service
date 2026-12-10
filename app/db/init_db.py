from app.db.base import Base
from app.db.session import get_engine

# Importing this model registers the table on Base.metadata
from app.models.test_item import TestItem  # noqa: F401


def init_db() -> None:
    """Create any database tables that don't exist yet.

    Fails if Postgres is not running. Changes to a model after its table exists
    don't apply. Use migrations to update previously initialized tables.
    """
    Base.metadata.create_all(get_engine())


if __name__ == "__main__":
    init_db()
    print("Initialized database. Created missing tables.")
