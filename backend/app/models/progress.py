from datetime import datetime

from sqlalchemy import JSON, Boolean, DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class StudyProgress(Base):
    __tablename__ = "study_progress"
    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("question_categories.id"), unique=True)
    attempts: Mapped[int] = mapped_column(Integer, default=0)
    correct: Mapped[int] = mapped_column(Integer, default=0)
    last_attempt_at: Mapped[datetime | None] = mapped_column(DateTime)
    streak: Mapped[int] = mapped_column(Integer, default=0)
    mastery_status: Mapped[str] = mapped_column(String(20), default="new")


class QuestionStat(Base):
    """Per-question memory that drives mistake review and spaced review."""

    __tablename__ = "question_stats"
    __table_args__ = (UniqueConstraint("category_id", "content_hash", name="uq_question_stats_leaf_hash"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    content_hash: Mapped[str] = mapped_column(String(40))
    category_id: Mapped[int] = mapped_column(ForeignKey("question_categories.id"), index=True)
    attempts: Mapped[int] = mapped_column(Integer, default=0)
    correct: Mapped[int] = mapped_column(Integer, default=0)
    ever_wrong: Mapped[bool] = mapped_column(Boolean, default=False)
    last_ok: Mapped[bool] = mapped_column(Boolean, default=False)
    streak: Mapped[int] = mapped_column(Integer, default=0)
    last_at: Mapped[datetime | None] = mapped_column(DateTime)
    due_at: Mapped[datetime | None] = mapped_column(DateTime, index=True)
    first_ok: Mapped[bool] = mapped_column(Boolean, default=False)
    difficulty: Mapped[int] = mapped_column(Integer, default=1)
    days_json: Mapped[list | None] = mapped_column(JSON, default=list)  # distinct correct days since the last mistake
