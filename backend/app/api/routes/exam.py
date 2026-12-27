from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_session
from app.repositories import exam as repo
from app.schemas.exam import AnswerIn, MarkIn, ReflectionIn, SessionCreate, SessionSummary, SessionView
from app.services import exam as engine
from app.services.views import session_view

router = APIRouter(prefix="/api/sessions")


def _guard(fn):
    try:
        return fn()
    except engine.ExamError as e:
        raise HTTPException(e.status, str(e)) from None


@router.post("", response_model=SessionView, status_code=201)
def create(body: SessionCreate, db: Session = Depends(get_session)):
    return session_view(_guard(lambda: engine.create(db, body)))


@router.get("", response_model=list[SessionSummary])
def history(db: Session = Depends(get_session)):
    return repo.sessions(db)


@router.get("/{sid}", response_model=SessionView)
def read(sid: int, db: Session = Depends(get_session)):
    return session_view(_guard(lambda: engine.get(db, sid)))


@router.put("/{sid}/answers/{pos}", response_model=SessionView)
def answer(sid: int, pos: int, body: AnswerIn, db: Session = Depends(get_session)):
    _guard(lambda: engine.answer(db, sid, pos, body.chosen, body.time_spent_s))
    return session_view(engine.get(db, sid))


@router.put("/{sid}/answers/{pos}/reflection", response_model=SessionView)
def reflection(sid: int, pos: int, body: ReflectionIn, db: Session = Depends(get_session)):
    _guard(lambda: engine.reflect(db, sid, pos, body.error_category, body.reflection))
    return session_view(engine.get(db, sid))


@router.put("/{sid}/questions/{pos}/mark", response_model=SessionView)
def mark(sid: int, pos: int, body: MarkIn, db: Session = Depends(get_session)):
    _guard(lambda: engine.mark(db, sid, pos, body.marked))
    return session_view(engine.get(db, sid))


@router.post("/{sid}/submit", response_model=SessionView)
def submit(sid: int, db: Session = Depends(get_session)):
    return session_view(_guard(lambda: engine.submit_by_id(db, sid)))
