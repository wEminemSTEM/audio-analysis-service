from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class TestItem(Base):
    """Test table for checking that database setup works end to end."""
    __tablename__ = "test_items"
    # Class name starts with Test, manually excluding class from pytest to prevent warning flag.
    __test__ = False

    id: Mapped[int] = mapped_column(primary_key=True)
    message: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
