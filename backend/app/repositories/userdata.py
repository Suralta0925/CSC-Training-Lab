"""Queries behind export and reset of the learner's own data."""

from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from app.models import ExamSession, QuestionCategory, QuestionStat, SessionQuestion, StudyProgress, UserAnswer


def sessions_in_order(db: Session):
    return db.scalars(select(ExamSession).order_by(ExamSession.id))


def session_questions(db: Session, session_id: int):
    return db.scalars(
        select(SessionQuestion).where(SessionQuestion.session_id == session_id).order_by(SessionQuestion.position)
    )


def leaf_key_by_category_id(db: Session) -> dict[int, str]:
    return {c.id: c.leaf_key for c in db.scalars(select(QuestionCategory))}


def all_question_stats(db: Session):
    return db.scalars(select(QuestionStat))


def counts(db: Session) -> dict[str, int]:
    return {
        "sessions": db.scalar(select(func.count()).select_from(ExamSession)) or 0,
        "answers": db.scalar(select(func.count()).select_from(UserAnswer)) or 0,
    }


def delete_all_progress(db: Session) -> None:
    for model in (UserAnswer, SessionQuestion, ExamSession, QuestionStat, StudyProgress):
        db.execute(delete(model))
