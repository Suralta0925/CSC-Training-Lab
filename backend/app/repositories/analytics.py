"""Read queries behind the analytics page."""

from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import ExamSession, QuestionCategory, QuestionStat, SessionQuestion, Subject, UserAnswer
from app.repositories import exam as repo


def answered_rows(db: Session):
    """One row per counted, graded answer, oldest first, with the category it belongs to."""
    return db.execute(
        select(
            QuestionCategory.id,
            QuestionCategory.leaf_key,
            QuestionCategory.name,
            QuestionCategory.topic_name,
            QuestionCategory.subject_id,
            SessionQuestion.content_hash,
            UserAnswer.is_correct,
            UserAnswer.answered_at,
            UserAnswer.error_category,
        )
        .join(SessionQuestion, SessionQuestion.category_id == QuestionCategory.id)
        .join(UserAnswer, UserAnswer.session_question_id == SessionQuestion.id)
        .join(ExamSession, ExamSession.id == SessionQuestion.session_id)
        .where(UserAnswer.is_correct.is_not(None), repo.counted())
        .order_by(UserAnswer.answered_at, UserAnswer.id)
    ).all()


def subjects_by_id(db: Session) -> dict[int, Subject]:
    return {s.id: s for s in db.scalars(select(Subject))}


def due_for_review_count(db: Session, now: datetime) -> int:
    return (
        db.scalar(
            select(func.count())
            .select_from(QuestionStat)
            .where(QuestionStat.ever_wrong.is_(True), QuestionStat.due_at.is_not(None), QuestionStat.due_at <= now)
        )
        or 0
    )


def latest_unfinished_session(db: Session) -> ExamSession | None:
    return db.scalar(
        select(ExamSession).where(ExamSession.submitted_at.is_(None)).order_by(ExamSession.id.desc()).limit(1)
    )
