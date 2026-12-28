"""Read-only study analytics: streak, daily accuracy, per-subject and per-category tables, error causes."""

from collections import defaultdict
from datetime import date, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import ExamSession, QuestionCategory, QuestionStat, SessionQuestion, Subject, UserAnswer
from app.repositories import exam as repo

from . import progress


def _rows(db: Session):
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


def streak(days: set[date], today: date) -> int:
    """Consecutive study days ending today, or yesterday if nothing was done yet today."""
    d = today if today in days else today - timedelta(days=1)
    n = 0
    while d in days:
        n += 1
        d -= timedelta(days=1)
    return n


def build(db: Session, now: datetime | None = None) -> dict:
    now = now or datetime.now()
    rows = _rows(db)
    counts = repo.counts_by_category(db)
    subjects = {s.id: s for s in db.scalars(select(Subject))}
    all_cats = repo.categories(db)
    leaves_total: dict[int, int] = defaultdict(int)
    for c in all_cats:
        leaves_total[c.subject_id] += 1

    by_day: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    by_subject: dict[int, list] = defaultdict(lambda: [0, 0, set()])
    by_leaf: dict[int, dict] = {}
    seen_first: set[tuple[int, str]] = set()
    causes: dict[str, int] = defaultdict(int)
    for cid, key, name, topic, sid, h, ok, at, err in rows:
        day = at.date().isoformat()
        by_day[day][0] += 1 if ok else 0
        by_day[day][1] += 1
        s = by_subject[sid]
        s[0] += 1 if ok else 0
        s[1] += 1
        s[2].add(cid)
        L = by_leaf.setdefault(
            cid,
            {
                "key": key,
                "name": name,
                "topic": topic,
                "attempts": 0,
                "correct": 0,
                "first_total": 0,
                "first_correct": 0,
                "last_at": None,
            },
        )
        L["attempts"] += 1
        L["correct"] += 1 if ok else 0
        L["last_at"] = at
        if (cid, h) not in seen_first:
            seen_first.add((cid, h))
            L["first_total"] += 1
            L["first_correct"] += 1 if ok else 0
        if not ok and err:
            causes[err] += 1

    leaves = []
    statuses = progress.leaf_statuses(db, {cid: counts.get(cid, 0) or 5 for cid in by_leaf})
    for cid, L in by_leaf.items():
        st = statuses[cid]
        leaves.append(
            {
                "key": L["key"],
                "name": L["name"],
                "topic": L["topic"],
                "attempts": L["attempts"],
                "correct": L["correct"],
                "wrong": L["attempts"] - L["correct"],
                "accuracy": round(L["correct"] / L["attempts"], 3),
                "first_attempt_accuracy": round(L["first_correct"] / L["first_total"], 3) if L["first_total"] else None,
                "recent": st.get("recent"),
                "status": {"code": st["code"], "label": st["label"]},
                "last_at": L["last_at"].isoformat(),
            }
        )
    leaves.sort(key=lambda x: (x["recent"] if x["recent"] is not None else 1, x["accuracy"]))

    day_list = [{"date": d, "correct": v[0], "total": v[1]} for d, v in sorted(by_day.items())][-14:]
    subj = [
        {
            "code": s.code,
            "name": s.name,
            "attempts": by_subject[s.id][1] if s.id in by_subject else 0,
            "correct": by_subject[s.id][0] if s.id in by_subject else 0,
            "accuracy": round(by_subject[s.id][0] / by_subject[s.id][1], 3) if s.id in by_subject else None,
            "categories_tried": len(by_subject[s.id][2]) if s.id in by_subject else 0,
            "categories_total": leaves_total[s.id],
        }
        for s in sorted(subjects.values(), key=lambda s: s.code)
    ]
    total = len(rows)
    correct = sum(1 for r in rows if r[6])
    first = [v for v in by_leaf.values()]
    ft, fc = sum(v["first_total"] for v in first), sum(v["first_correct"] for v in first)
    due = (
        db.query(QuestionStat)
        .filter(QuestionStat.ever_wrong.is_(True), QuestionStat.due_at.is_not(None), QuestionStat.due_at <= now)
        .count()
    )
    unfinished = db.scalar(
        select(ExamSession).where(ExamSession.submitted_at.is_(None)).order_by(ExamSession.id.desc()).limit(1)
    )
    return {
        "attempts": total,
        "correct": correct,
        "accuracy": round(correct / total, 3) if total else None,
        "first_attempt_accuracy": round(fc / ft, 3) if ft else None,
        "streak": streak({datetime.fromisoformat(d).date() for d in by_day}, now.date()),
        "due_for_review": due,
        "by_day": day_list,
        "by_subject": subj,
        "error_causes": sorted(({"category": k, "count": v} for k, v in causes.items()), key=lambda x: -x["count"]),
        "leaves": leaves,
        "recent_leaves": sorted(leaves, key=lambda x: x["last_at"], reverse=True)[:5],
        "unfinished": {"id": unfinished.id, "label": unfinished.label} if unfinished else None,
        "bank": {"questions": sum(counts.values()), "categories": len(all_cats)},
    }
