"""Word-origin notes. Content, not learner data: installed from data files and never deleted by an update.

An entry says where a word comes from. Two separate things describe how far to trust it:
* the reference: `source_id` and `source_ref` say where the claim was taken from or can be looked up;
* the verification: `verification_status` and the `verified_*` fields say that a person actually checked the claim against that
  reference. Having a reference alone never makes an entry verified (enforced by a CHECK constraint).
"""

from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

STATUSES = ("unverified", "verified", "disputed")
METHODS = ("owner_review", "reference_checked", "two_references")
SOURCE_KINDS = ("authored", "reference", "wiktionary", "owner")

# A verified row needs a reference AND evidence of the check: who, when, how, and what was compared.
VERIFIED_CHECK = (
    "verification_status <> 'verified' OR ("
    "source_id IS NOT NULL AND source_ref <> '' AND verified_by IS NOT NULL AND verified_by <> '' "
    "AND verified_at IS NOT NULL AND verification_method IS NOT NULL AND verification_note <> '')"
)


class EtymologySource(Base):
    """Where claims come from, with the licence and the credit line that must be shown for it."""

    __tablename__ = "etymology_sources"
    __table_args__ = (CheckConstraint(f"kind IN {SOURCE_KINDS!r}", name="ck_etymology_source_kind"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    key: Mapped[str] = mapped_column(String(64), unique=True)
    name: Mapped[str] = mapped_column(String(200))
    kind: Mapped[str] = mapped_column(String(20))
    license: Mapped[str] = mapped_column(String(100), default="")
    attribution_text: Mapped[str] = mapped_column(Text, default="")
    url: Mapped[str] = mapped_column(String(500), default="")
    retrieved_at: Mapped[datetime | None] = mapped_column(DateTime)
    notes: Mapped[str] = mapped_column(Text, default="")


class EtymologyEntry(Base):
    __tablename__ = "etymology_entries"
    __table_args__ = (
        # One entry per word and sense. `pos` and `sense_key` default to '' so a word with a single origin needs neither,
        # and a second sense is just another row (no migration).
        Index("uq_etymology_word_sense", "lemma_norm", "pos", "sense_key", unique=True),
        CheckConstraint(f"verification_status IN {STATUSES!r}", name="ck_etymology_status"),
        CheckConstraint(
            f"verification_method IS NULL OR verification_method IN {METHODS!r}", name="ck_etymology_method"
        ),
        CheckConstraint("origin_language <> ''", name="ck_etymology_language"),
        CheckConstraint(VERIFIED_CHECK, name="ck_etymology_verified_needs_evidence"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    lemma_norm: Mapped[str] = mapped_column(String(80))  # normalized lookup key (see services.etymology.normalize)
    lemma: Mapped[str] = mapped_column(String(80))  # display form
    pos: Mapped[str] = mapped_column(
        String(1), default=""
    )  # '' = any; 'n', 'v', 'a', 'r' only to split true homographs
    sense_key: Mapped[str] = mapped_column(String(80), default="")  # '' = the word's main or only origin
    sense_gloss: Mapped[str] = mapped_column(Text, default="")  # plain meaning that tells senses apart
    origin_language: Mapped[str] = mapped_column(String(80))
    root_word: Mapped[str] = mapped_column(String(120), default="")
    root_meaning: Mapped[str] = mapped_column(Text, default="")
    development: Mapped[str] = mapped_column(Text, default="")
    verification_status: Mapped[str] = mapped_column(String(12), default="unverified")
    verification_method: Mapped[str | None] = mapped_column(String(24))
    verified_by: Mapped[str | None] = mapped_column(String(80))
    verified_at: Mapped[datetime | None] = mapped_column(DateTime)
    verification_note: Mapped[str] = mapped_column(
        Text, default=""
    )  # what was compared; for 'disputed', what is disputed
    source_id: Mapped[int | None] = mapped_column(ForeignKey("etymology_sources.id"))
    source_ref: Mapped[str] = mapped_column(String(500), default="")
    revision: Mapped[int] = mapped_column(Integer, default=1)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    source: Mapped[EtymologySource | None] = relationship()
