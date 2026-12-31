"""Centralised examination engine. Knows nothing about how questions are generated."""

import random
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.generators.base import QuestionDraft
from app.models import ExamSession, SessionQuestion, Subject, UserAnswer
from app.repositories import exam as repo
from app.repositories import examinations
from app.schemas.exam import SessionCreate
from app.services import progress, questions

GRACE_S = 5


class ExamError(Exception):
    def __init__(self, message: str, status: int = 400):
        super().__init__(message)
        self.status = status


def mock_structure(db: Session) -> dict:
    """Mock examination layout of the current examination: {items, minutes, distribution}."""
    cur = examinations.current(db)
    mock = (cur.settings_json or {}).get("mock") if cur else None
    if not mock:
        raise ExamError("This examination has no mock examination.", 409)
    return mock


def _select(db: Session, req: SessionCreate, rng: random.Random):
    cats = repo.categories(db)
    subj_by_id = {s.id: s.code for s in repo.subjects(db)}
    seen: set[str] = set()
    if req.mode == "mock":
        picked = []
        for code, n in mock_structure(db)["distribution"].items():
            picked += questions.spread(db, [c for c in cats if subj_by_id[c.subject_id] == code], n, None, rng, seen)
        return picked
    if req.mode == "mistakes":
        picked = []
        now = datetime.now()
        by_id = {c.id: c for c in cats}
        for s in sorted(repo.missed_stats(db), key=lambda x: x.due_at or now):
            if s.category_id not in by_id or (s.last_ok and s.streak >= 3):
                continue
            snap = repo.latest_snapshot(db, s.category_id, s.content_hash)
            if snap and len(picked) < req.count:
                cat = by_id[snap.category_id]
                d = snap.snapshot_json
                picked.append(
                    (
                        cat,
                        QuestionDraft(
                            leaf_key=cat.leaf_key,
                            difficulty=d["difficulty"],
                            stem=d["stem"],
                            options=d["options"],
                            answer=d["answer"],
                            explanations=d["explanations"],
                            passage=d.get("passage"),
                            extra=d.get("extra") or {},
                            concept=d.get("concept"),
                            tip=d.get("tip"),
                            source=d.get("source", "curated"),
                            seed=d.get("seed"),
                        ).shuffled(rng),
                    )
                )
        if not picked:
            raise ExamError("There are no missed questions to review yet.", 409)
        return picked
    if req.mode == "topic":
        scope = [c for c in cats if c.leaf_key in req.leaf_keys or (req.topic_code and c.topic_code == req.topic_code)]
    elif req.mode == "subject":
        scope = [c for c in cats if subj_by_id[c.subject_id] == req.subject_code]
    else:  # mixed
        scope = [c for c in cats if not req.leaf_keys or c.leaf_key in req.leaf_keys]
    if not scope:
        raise ExamError("No matching categories.", 404)
    picked = questions.spread(db, scope, req.count, req.difficulty, rng, seen)
    if not picked:
        raise ExamError("No questions are available for that selection.", 409)
    return picked


_MODE_LABELS = {"mixed": "Mixed practice", "mistakes": "Mistake review", "mock": "Mock examination"}


def default_label(db: Session, req: SessionCreate, picked: list) -> str:
    """A readable name for a session: the student's own label, else the category, topic or subject practised."""
    if req.label and req.label.strip():
        return req.label.strip()[:200]
    cats = {c.id: c for c, _ in picked}.values()
    if req.mode == "topic":
        names = {c.name for c in cats}
        topics = {c.topic_name for c in cats}
        if len(names) == 1:
            return names.pop()
        if len(topics) == 1:
            return topics.pop()
    if req.mode == "subject":
        subject = db.scalar(select(Subject).where(Subject.code == req.subject_code))
        if subject:
            return subject.name
    return _MODE_LABELS.get(req.mode, req.mode.title())


def create(db: Session, req: SessionCreate, now: datetime | None = None) -> ExamSession:
    now = now or datetime.now()
    seed = req.seed if req.seed is not None else random.SystemRandom().getrandbits(31)
    rng = random.Random(seed)
    picked = _select(db, req, rng)
    minutes = mock_structure(db)["minutes"] if req.mode == "mock" else req.minutes
    sess = ExamSession(
        mode=req.mode,
        label=default_label(db, req, picked),
        seed=seed,
        started_at=now,
        deadline_at=now + timedelta(minutes=minutes) if minutes else None,
        total=len(picked),
        scope_json=req.model_dump(exclude={"seed"}),
    )
    for i, (cat, d) in enumerate(picked):
        sess.questions.append(
            SessionQuestion(
                position=i, category_id=cat.id, content_hash=d.content_hash(), snapshot_json=d.to_snapshot()
            )
        )
    db.add(sess)
    db.flush()
    return sess


def _is_exam(sess: ExamSession) -> bool:
    return sess.mode == "mock" or sess.deadline_at is not None


def _expire(db: Session, sess: ExamSession, now: datetime) -> None:
    if sess.submitted_at is None and sess.deadline_at and now > sess.deadline_at + timedelta(seconds=GRACE_S):
        submit(db, sess, sess.deadline_at)


def get(db: Session, sid: int, now: datetime | None = None) -> ExamSession:
    now = now or datetime.now()
    sess = repo.session(db, sid)
    if sess is None:
        raise ExamError("Session not found.", 404)
    _expire(db, sess, now)
    return sess


def _sq(sess: ExamSession, pos: int) -> SessionQuestion:
    if not 0 <= pos < len(sess.questions):
        raise ExamError("Question not found.", 404)
    return sess.questions[pos]


def answer(
    db: Session, sid: int, pos: int, chosen: int, time_spent: float | None = None, now: datetime | None = None
) -> SessionQuestion:
    now = now or datetime.now()
    sess = get(db, sid, now)
    if sess.submitted_at:
        raise ExamError("This session has been submitted.", 409)
    sq = _sq(sess, pos)
    snap = sq.snapshot_json
    if not 0 <= chosen < len(snap["options"]):
        raise ExamError("Invalid option.", 400)
    exam = _is_exam(sess)
    if sq.answer is not None and not exam:
        raise ExamError("This answer is already locked. Use the reflection to learn from it.", 409)
    ok = chosen == snap["answer"]
    if sq.answer is None:
        sq.answer = UserAnswer(chosen_position=chosen, is_correct=ok, answered_at=now, time_spent_s=time_spent)
    else:
        sq.answer.chosen_position, sq.answer.is_correct, sq.answer.answered_at = chosen, ok, now
        sq.answer.time_spent_s = time_spent
    db.flush()
    if not exam:  # practice: feedback is immediate, so progress updates immediately
        _record(db, sq, ok, now)
    return sq


def _record(db: Session, sq: SessionQuestion, ok: bool, now: datetime) -> None:
    progress.apply_attempt(db, sq.category_id, sq.content_hash, sq.snapshot_json["difficulty"], ok, now)
    pool = len(repo.curated_for(db, sq.category_id)) or 5
    db.flush()
    progress.refresh_category(db, sq.category_id, pool, now)


def mark(db: Session, sid: int, pos: int, marked: bool) -> SessionQuestion:
    sess = get(db, sid)
    if sess.submitted_at:
        raise ExamError("This session has been submitted.", 409)
    sq = _sq(sess, pos)
    sq.marked_for_review = marked
    return sq


def reflect(db: Session, sid: int, pos: int, error_category: str | None, text: str | None) -> SessionQuestion:
    sess = get(db, sid)
    sq = _sq(sess, pos)
    if sq.answer is None:
        raise ExamError("Answer the question before reflecting.", 409)
    if error_category and error_category not in progress.ERROR_CATEGORIES:
        raise ExamError("Unknown error category.", 400)
    sq.answer.error_category, sq.answer.reflection = error_category, text
    return sq


def submit(db: Session, sess: ExamSession, now: datetime | None = None) -> ExamSession:
    now = now or datetime.now()
    if sess.submitted_at:
        return sess
    sess.score = sum(1 for sq in sess.questions if sq.answer and sq.answer.is_correct)
    sess.submitted_at = now  # set first: progress queries count timed answers only once submitted
    sess.duration_s = int((now - sess.started_at).total_seconds())
    db.flush()
    if _is_exam(sess):  # exam answers count only now
        for sq in sess.questions:
            if sq.answer is not None:
                _record(db, sq, bool(sq.answer.is_correct), now)
    db.flush()
    return sess


def submit_by_id(db: Session, sid: int) -> ExamSession:
    return submit(db, get(db, sid))
