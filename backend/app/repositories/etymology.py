"""Queries for word-origin notes. All SQL for the feature lives here."""

from collections.abc import Iterable

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import EtymologyEntry, EtymologySource


def source_by_key(db: Session, key: str) -> EtymologySource | None:
    return db.scalar(select(EtymologySource).where(EtymologySource.key == key))


def entries_for(db: Session, lemma_norms: Iterable[str]) -> list[EtymologyEntry]:
    """Every entry for these normalized words, with its source, in one query (uses the unique index on lemma_norm first)."""
    wanted = sorted(set(lemma_norms))
    if not wanted:
        return []
    stmt = (
        select(EtymologyEntry)
        .options(joinedload(EtymologyEntry.source))
        .where(EtymologyEntry.lemma_norm.in_(wanted))
        .order_by(EtymologyEntry.lemma_norm, EtymologyEntry.pos, EtymologyEntry.sense_key)
    )
    return list(db.scalars(stmt).unique())


def entry_by_identity(db: Session, lemma_norm: str, pos: str, sense_key: str) -> EtymologyEntry | None:
    return db.scalar(
        select(EtymologyEntry).where(
            EtymologyEntry.lemma_norm == lemma_norm, EtymologyEntry.pos == pos, EtymologyEntry.sense_key == sense_key
        )
    )


def count_entries(db: Session, status: str | None = None) -> int:
    stmt = select(EtymologyEntry.id)
    if status:
        stmt = stmt.where(EtymologyEntry.verification_status == status)
    return len(db.scalars(stmt).all())
