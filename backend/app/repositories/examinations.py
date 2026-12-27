"""Examination lookups. The learning code works on whichever examination is current; nothing here names CSC."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Examination


def active(db: Session) -> list[Examination]:
    return list(
        db.scalars(
            select(Examination).where(Examination.is_active.is_(True)).order_by(Examination.sort_order, Examination.id)
        )
    )


def current(db: Session) -> Examination | None:
    """The examination students study now: the first active one."""
    rows = active(db)
    return rows[0] if rows else None


def by_key(db: Session, key: str) -> Examination | None:
    return db.scalar(select(Examination).where(Examination.key == key))
