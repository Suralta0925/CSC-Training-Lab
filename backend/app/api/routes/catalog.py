from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_session
from app.generators import registry
from app.repositories import exam as repo
from app.repositories import examinations as exam_repo
from app.services import analytics, lessons, progress

router = APIRouter(prefix="/api")
EXAM_DATE = date(2027, 3, 14)


@router.get("/examinations")
def examinations_list(db: Session = Depends(get_session)):
    """Examinations students can see (active only)."""
    cur = exam_repo.current(db)
    return [
        {
            "key": e.key,
            "name": e.name,
            "description": e.description,
            "exam_type": e.exam_type,
            "content_version": e.content_version,
            "current": cur is not None and e.id == cur.id,
            "mock": (e.settings_json or {}).get("mock"),
        }
        for e in exam_repo.active(db)
    ]


@router.get("/subjects")
def subjects(db: Session = Depends(get_session)):
    counts = repo.counts_by_category(db)
    cats = repo.categories(db)
    with_lessons = lessons.leaf_keys_with_lessons()
    out = []
    for s in repo.subjects(db):
        topics: dict[str, dict] = {}
        for c in (c for c in cats if c.subject_id == s.id):
            t = topics.setdefault(c.topic_code, {"code": c.topic_code, "name": c.topic_name, "leaves": []})
            t["leaves"].append(
                {
                    "key": c.leaf_key,
                    "name": c.name,
                    "group": c.group_name,
                    "curated": counts.get(c.id, 0),
                    "generated": registry.get(c.leaf_key) is not None,
                    "lesson": c.leaf_key in with_lessons,
                }
            )
        out.append({"code": s.code, "name": s.name, "description": s.description, "topics": list(topics.values())})
    return out


@router.get("/lesson")
def lesson(key: str, db: Session = Depends(get_session)):
    """Learning material for one concept (leaf). `lesson` is null when none has been written yet."""
    out = lessons.describe(db, key)
    if out is None:
        raise HTTPException(404, "Concept not found.")
    return out


@router.get("/lessons/search")
def lesson_search(q: str = "", db: Session = Depends(get_session)):
    return lessons.search(db, q[:80])


@router.get("/progress")
def progress_overview(db: Session = Depends(get_session)):
    cats = {c.id: c for c in repo.categories(db)}
    counts = repo.counts_by_category(db)
    leaves = {}
    mine = [p for p in repo.all_progress(db) if p.category_id in cats]  # only the current examination's categories
    statuses = progress.leaf_statuses(db, {p.category_id: counts.get(p.category_id, 0) or 5 for p in mine})
    for p in mine:
        leaves[cats[p.category_id].leaf_key] = statuses[p.category_id]
    attempts = sum(p.attempts for p in mine)
    correct = sum(p.correct for p in mine)
    return {
        "days_left": (EXAM_DATE - date.today()).days,
        "exam_date": EXAM_DATE.isoformat(),
        "attempts": attempts,
        "correct": correct,
        "accuracy": round(correct / attempts, 3) if attempts else None,
        "leaves": leaves,
    }


@router.get("/mistakes")
def mistakes(db: Session = Depends(get_session)):
    out = []
    current = {c.id for c in repo.categories(db)}
    for s in repo.missed_stats(db):
        if s.category_id not in current:
            continue
        snap = repo.latest_snapshot(db, s.category_id, s.content_hash)
        if not snap:
            continue
        d = snap.snapshot_json
        out.append(
            {
                "hash": s.content_hash,
                "leaf": d["leaf"],
                "stem": d["stem"],
                "status": progress.mistake_status(s),
                "attempts": s.attempts,
                "correct": s.correct,
                "streak": s.streak,
                "due_at": s.due_at.isoformat() if s.due_at else None,
            }
        )
    return out


@router.get("/error-categories")
def error_categories():
    return progress.ERROR_CATEGORIES


@router.get("/analytics")
def analytics_overview(db: Session = Depends(get_session)):
    return analytics.build(db)
