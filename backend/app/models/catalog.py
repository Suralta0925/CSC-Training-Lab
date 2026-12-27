from sqlalchemy import JSON, Boolean, ForeignKey, Index, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Examination(Base):
    """An examination programme. `key` is the stable identifier; `is_active` controls whether students can see it."""

    __tablename__ = "examinations"
    id: Mapped[int] = mapped_column(primary_key=True)
    key: Mapped[str] = mapped_column(String(64), unique=True)
    name: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text, default="")
    exam_type: Mapped[str] = mapped_column(String(40), default="certification")
    content_version: Mapped[str] = mapped_column(String(32), default="0")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    settings_json: Mapped[dict | None] = mapped_column(JSON)


class Subject(Base):
    __tablename__ = "subjects"
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(4), unique=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text, default="")
    examination_id: Mapped[int | None] = mapped_column(ForeignKey("examinations.id"), index=True)


class QuestionCategory(Base):
    __tablename__ = "question_categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id"), index=True)
    topic_code: Mapped[str] = mapped_column(String(8))
    topic_name: Mapped[str] = mapped_column(String(150))
    group_name: Mapped[str | None] = mapped_column(String(150))
    name: Mapped[str] = mapped_column(String(200))
    leaf_key: Mapped[str] = mapped_column(String(300), unique=True)


class Question(Base):
    """Curated questions. Generated questions are stored only as session snapshots."""

    __tablename__ = "questions"
    __table_args__ = (Index("ix_questions_category_difficulty", "category_id", "difficulty"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("question_categories.id"))
    source: Mapped[str] = mapped_column(String(20), default="curated")
    difficulty: Mapped[int] = mapped_column(Integer, default=1)
    stem: Mapped[str] = mapped_column(Text)
    passage: Mapped[str | None] = mapped_column(Text)
    extra_json: Mapped[dict | None] = mapped_column(JSON)
    concept: Mapped[str | None] = mapped_column(String(200))
    tip: Mapped[str | None] = mapped_column(Text)
    content_hash: Mapped[str] = mapped_column(String(40), unique=True)
    options: Mapped[list["QuestionOption"]] = relationship(
        order_by="QuestionOption.position", cascade="all, delete-orphan"
    )


class QuestionOption(Base):
    __tablename__ = "question_options"
    __table_args__ = (UniqueConstraint("question_id", "position"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), index=True)
    position: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)
    is_correct: Mapped[bool] = mapped_column(Boolean, default=False)
    explanation: Mapped[str] = mapped_column(Text, default="")


class ConceptPrerequisite(Base):
    """`prerequisite_id` should be understood before `concept_id` (many per concept, not a linear sequence)."""

    __tablename__ = "concept_prerequisites"
    concept_id: Mapped[int] = mapped_column(ForeignKey("question_categories.id"), primary_key=True)
    prerequisite_id: Mapped[int] = mapped_column(ForeignKey("question_categories.id"), primary_key=True)
