"""Spaced review, mistake status and mastery rules (ported from the Artifact's engine.js)."""

from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.models import QuestionStat, StudyProgress
from app.repositories import exam as repo

GAPS = [1, 3, 7, 16, 35]  # days between reviews of a previously missed question
ERROR_CATEGORIES = [
    "Concept misunderstanding",
    "Forgot the rule or formula",
    "Misread the question",
    "Calculation mistake",
    "Confused between similar concepts",
    "Careless mistake",
    "Guessed the answer",
    "Time pressure",
]


def apply_attempt(
    db: Session, category_id: int, content_hash: str, difficulty: int, ok: bool, now: datetime
) -> QuestionStat:
    s = repo.stat(db, category_id, content_hash)
    if s is None:
        s = QuestionStat(
            content_hash=content_hash,
            category_id=category_id,
            attempts=0,
            correct=0,
            streak=0,
            ever_wrong=False,
            last_ok=False,
            first_ok=ok,
            difficulty=difficulty,
            days_json=[],
        )
        db.add(s)
    s.attempts += 1
    s.difficulty = difficulty
    today = now.date().isoformat()
    days = list(s.days_json or [])
    if ok:
        s.correct += 1
        if today not in days:
            days.append(today)
            days = days[-5:]
            s.streak += 1
        s.due_at = now + timedelta(days=GAPS[min(max(s.streak, 1), len(GAPS)) - 1]) if s.ever_wrong else None
    else:
        s.ever_wrong = True
        s.streak = 0
        days = []
        s.due_at = now
    s.days_json = days
    s.last_ok = ok
    s.last_at = now
    return s


def mistake_status(s: QuestionStat) -> str | None:
    if not s.ever_wrong:
        return None
    if not s.last_ok:
        return "wrong"
    return "consistent" if s.streak >= 3 else "recovering"


def leaf_statuses(db: Session, pool_sizes: dict[int, int]) -> dict[int, dict]:
    """leaf_status for many categories with two queries in total (no per-leaf round trips)."""
    answers = repo.all_category_answers(db)
    distinct = repo.distinct_question_counts(db)
    return {
        cid: leaf_status(db, cid, pool, answers=answers.get(cid, []), distinct=distinct.get(cid, 0))
        for cid, pool in pool_sizes.items()
    }


def leaf_status(
    db: Session,
    category_id: int,
    pool_size: int,
    answers: list | None = None,
    distinct: int | None = None,
) -> dict:
    """Mastery: >= 6 answers over >= 2 days, >= 85% of the last 10, enough distinct questions, one correct non-easy item."""
    if answers is None:
        answers = repo.category_answers(db, category_id)
    n = len(answers)
    if n == 0:
        return {"code": "none", "label": "Not started", "attempts": 0, "recent": None}
    days = {a[1].date() for a in answers}
    recent_list = answers[-10:]
    recent = sum(1 for a in recent_list if a[0]) / len(recent_list)
    if distinct is None:
        distinct = db.query(QuestionStat).filter(QuestionStat.category_id == category_id).count()
    need = min(5, pool_size)
    hard = any(a[0] and a[2] > 1 for a in answers)
    info = {"attempts": n, "recent": round(recent, 3), "days": len(days), "distinct_questions": distinct}
    if n < 5 and not (distinct >= pool_size and n >= 3):
        return {**info, "code": "thin", "label": "Not enough practice"}
    if recent < 0.6:
        return {**info, "code": "weak", "label": "Needs attention"}
    if recent >= 0.85 and n >= 6 and distinct >= need and len(days) >= 2 and hard:
        return {**info, "code": "master", "label": "Mastered"}
    return {**info, "code": "dev", "label": "Developing"}


def refresh_category(db: Session, category_id: int, pool_size: int, now: datetime) -> None:
    answers = repo.category_answers(db, category_id)
    p = repo.progress(db, category_id) or StudyProgress(category_id=category_id)
    if p.id is None:
        db.add(p)
    p.attempts = len(answers)
    p.correct = sum(1 for a in answers if a[0])
    p.last_attempt_at = now
    p.streak = 0
    for a in reversed(answers):
        if a[0]:
            p.streak += 1
        else:
            break
    p.mastery_status = leaf_status(db, category_id, pool_size)["code"]
