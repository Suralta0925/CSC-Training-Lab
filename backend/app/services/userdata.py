"""Export and reset of the learner's own data (answers, sessions, mistake memory). Never touches the question bank."""

from datetime import datetime

from sqlalchemy.orm import Session

from app.repositories import userdata as repo

EXPORT_VERSION = 1


def export_all(db: Session) -> dict:
    sessions = []
    for s in repo.sessions_in_order(db):
        qs = []
        for sq in repo.session_questions(db, s.id):
            a = sq.answer
            qs.append(
                {
                    "position": sq.position,
                    "leaf": sq.snapshot_json.get("leaf"),
                    "stem": sq.snapshot_json.get("stem"),
                    "options": sq.snapshot_json.get("options"),
                    "answer": sq.snapshot_json.get("answer"),
                    "marked": sq.marked_for_review,
                    "chosen": a.chosen_position if a else None,
                    "is_correct": a.is_correct if a else None,
                    "error_category": a.error_category if a else None,
                    "reflection": a.reflection if a else None,
                }
            )
        sessions.append(
            {
                "id": s.id,
                "mode": s.mode,
                "label": s.label,
                "started_at": s.started_at.isoformat(),
                "submitted_at": s.submitted_at.isoformat() if s.submitted_at else None,
                "score": s.score,
                "total": s.total,
                "questions": qs,
            }
        )
    leaf_by_id = repo.leaf_key_by_category_id(db)
    stats = [
        {
            "leaf": leaf_by_id.get(x.category_id),
            "content_hash": x.content_hash,
            "attempts": x.attempts,
            "correct": x.correct,
            "ever_wrong": x.ever_wrong,
            "streak": x.streak,
            "due_at": x.due_at.isoformat() if x.due_at else None,
        }
        for x in repo.all_question_stats(db)
    ]
    return {
        "app": "csc-training-lab",
        "version": EXPORT_VERSION,
        "exported_at": datetime.now().isoformat(),
        "sessions": sessions,
        "question_stats": stats,
    }


def reset_progress(db: Session) -> dict:
    """Delete all answers, sessions and review memory. Settings and the question bank are kept."""
    counts = repo.counts(db)
    repo.delete_all_progress(db)
    return counts
