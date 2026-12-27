"""All database access for exams and progress lives here (no SQL in services' logic or generators)."""

from datetime import datetime

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, selectinload

from app.models import (
    ExamSession,
    Question,
    QuestionCategory,
    QuestionStat,
    SessionQuestion,
    StudyProgress,
    Subject,
    UserAnswer,
)
from app.repositories import examinations


def _current_id(db: Session) -> int | None:
    cur = examinations.current(db)
    return cur.id if cur else None


def categories(db: Session) -> list[QuestionCategory]:
    """Leaves of the current examination."""
    return list(
        db.scalars(
            select(QuestionCategory)
            .join(Subject, QuestionCategory.subject_id == Subject.id)
            .where(Subject.examination_id == _current_id(db))
            .order_by(QuestionCategory.id)
        )
    )


def category_by_key(db: Session, key: str) -> QuestionCategory | None:
    return db.scalar(select(QuestionCategory).where(QuestionCategory.leaf_key == key))


def subjects(db: Session) -> list[Subject]:
    return list(db.scalars(select(Subject).where(Subject.examination_id == _current_id(db)).order_by(Subject.id)))


def curated_for(db: Session, category_id: int) -> list[Question]:
    return list(
        db.scalars(select(Question).where(Question.category_id == category_id).options(selectinload(Question.options)))
    )


def stats_for(db: Session, category_id: int) -> dict[str, QuestionStat]:
    return {s.content_hash: s for s in db.scalars(select(QuestionStat).where(QuestionStat.category_id == category_id))}


def stat(db: Session, category_id: int, content_hash: str) -> QuestionStat | None:
    return db.scalar(
        select(QuestionStat).where(QuestionStat.category_id == category_id, QuestionStat.content_hash == content_hash)
    )


def missed_stats(db: Session) -> list[QuestionStat]:
    return list(db.scalars(select(QuestionStat).where(QuestionStat.ever_wrong.is_(True))))


def latest_snapshot(db: Session, category_id: int, content_hash: str) -> SessionQuestion | None:
    return db.scalar(
        select(SessionQuestion)
        .where(SessionQuestion.category_id == category_id, SessionQuestion.content_hash == content_hash)
        .order_by(SessionQuestion.id.desc())
        .limit(1)
    )


def session(db: Session, sid: int) -> ExamSession | None:
    return db.scalar(
        select(ExamSession)
        .where(ExamSession.id == sid)
        .options(selectinload(ExamSession.questions).selectinload(SessionQuestion.answer))
    )


def sessions(db: Session, limit: int = 100) -> list[ExamSession]:
    return list(db.scalars(select(ExamSession).order_by(ExamSession.id.desc()).limit(limit)))


def counted():
    """An answer counts toward progress in practice sessions at once, and in timed sessions only after submit."""
    return or_(ExamSession.deadline_at.is_(None), ExamSession.submitted_at.is_not(None))


def category_answers(db: Session, category_id: int) -> list[tuple[bool | None, datetime, str]]:
    """(is_correct, answered_at, difficulty-tag) for every answered question in a category, oldest first."""
    rows = db.execute(
        select(UserAnswer.is_correct, UserAnswer.answered_at, SessionQuestion.snapshot_json)
        .join(SessionQuestion, SessionQuestion.id == UserAnswer.session_question_id)
        .join(ExamSession, ExamSession.id == SessionQuestion.session_id)
        .where(SessionQuestion.category_id == category_id, UserAnswer.is_correct.is_not(None), counted())
        .order_by(UserAnswer.answered_at, UserAnswer.id)
    ).all()
    return [(r[0], r[1], r[2].get("difficulty", 1)) for r in rows]


def progress(db: Session, category_id: int) -> StudyProgress | None:
    return db.scalar(select(StudyProgress).where(StudyProgress.category_id == category_id))


def all_progress(db: Session) -> list[StudyProgress]:
    return list(db.scalars(select(StudyProgress)))


def counts_by_category(db: Session) -> dict[int, int]:
    return dict(db.execute(select(Question.category_id, func.count()).group_by(Question.category_id)).all())
