"""Builds API views from sessions. Answers stay hidden until the learner is allowed to see them."""

from datetime import datetime

from app.models import ExamSession
from app.schemas.exam import QuestionView, SessionView
from app.services.exam import _is_exam


def session_view(sess: ExamSession, now: datetime | None = None) -> SessionView:
    now = now or datetime.now()
    exam = _is_exam(sess)
    done = sess.submitted_at is not None
    qs = []
    for sq in sess.questions:
        s, a = sq.snapshot_json, sq.answer
        revealed = done or (not exam and a is not None)
        qs.append(
            QuestionView(
                position=sq.position,
                leaf=s["leaf"],
                stem=s["stem"],
                passage=s.get("passage"),
                extra=s.get("extra") or {},
                options=s["options"],
                difficulty=s["difficulty"],
                marked=sq.marked_for_review,
                chosen=a.chosen_position if a else None,
                locked=a is not None and (done or not exam),
                revealed=revealed,
                answer=s["answer"] if revealed else None,
                is_correct=a.is_correct if (a and revealed) else None,
                explanations=s["explanations"] if revealed else None,
                concept=s.get("concept") if revealed else None,
                tip=s.get("tip") if revealed else None,
                error_category=a.error_category if a else None,
                reflection=a.reflection if a else None,
            )
        )
    remaining = None
    if sess.deadline_at and not done:
        remaining = max(0, int((sess.deadline_at - now).total_seconds()))
    return SessionView(
        id=sess.id,
        mode=sess.mode,
        label=sess.label,
        started_at=sess.started_at,
        deadline_at=sess.deadline_at,
        remaining_s=remaining,
        submitted_at=sess.submitted_at,
        score=sess.score,
        total=sess.total,
        answered=sum(1 for sq in sess.questions if sq.answer),
        questions=qs,
    )
