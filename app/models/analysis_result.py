from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import ARRAY, DOUBLE_PRECISION

from app.db.base import Base


class AnalysisResult(Base):
    """A result from the analysis of a specific track."""
    __tablename__ = "analysis_results"

    id: Mapped[int] = mapped_column(primary_key=True)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.id", ondelete="CASCADE"), unique=True)
    tempo: Mapped[float | None] = mapped_column(DOUBLE_PRECISION)
    beats: Mapped[list[float]] = mapped_column(ARRAY(DOUBLE_PRECISION))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
