"""Word-origin notes: normalize a word, validate and install a data pack, look an origin up.

Rules that keep the notes honest:
* A note is 'verified' only when a person actually checked it against a reference. A reference alone is not enough, and a note
  whose own source is 'authored' (our own writing) can never verify itself.
* Installing a pack never deletes rows and never changes a verified row.
* A lookup that cannot tell which sense is meant returns nothing rather than guessing.
"""

import re
import unicodedata
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime

from sqlalchemy.orm import Session

from app.models import EtymologyEntry, EtymologySource
from app.models.etymology import METHODS, SOURCE_KINDS, STATUSES
from app.repositories import etymology as repo

PACK_VERSION = 1
MIN_NOTE = 20  # characters: "checked" is not a note
POS = ("", "n", "v", "a", "r")
_KEEP = re.compile(r"[^a-z0-9' -]+")


def normalize(word: str) -> str:
    """Lookup key: NFKD without accents, lower case, only letters, digits, apostrophes and hyphens, single spaces."""
    s = unicodedata.normalize("NFKD", word or "")
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower().replace("\u2019", "'")
    s = _KEEP.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip(" '-")


@dataclass(frozen=True)
class SourceInfo:
    name: str
    kind: str
    license: str
    attribution: str
    url: str


@dataclass(frozen=True)
class EtymologyNote:
    """What the UI will show. `status` decides the badge: only 'verified' may be presented as established."""

    lemma: str
    origin_language: str
    root_word: str
    root_meaning: str
    development: str
    status: str
    verification_note: str
    source: SourceInfo | None
    source_ref: str
    sense_gloss: str

    @property
    def is_verified(self) -> bool:
        return self.status == "verified"


def _note(e: EtymologyEntry) -> EtymologyNote:
    s = e.source
    src = SourceInfo(s.name, s.kind, s.license, s.attribution_text, s.url) if s else None
    return EtymologyNote(
        e.lemma, e.origin_language, e.root_word, e.root_meaning, e.development, e.verification_status,
        e.verification_note, src, e.source_ref, e.sense_gloss,
    )  # fmt: skip


# ------------------------------------------------------------------ validation
def validate_pack(pack: dict) -> list[str]:
    """Problems with a data pack (empty list = installable). Nothing is written."""
    errs: list[str] = []
    if pack.get("version") != PACK_VERSION:
        errs.append(f"version must be {PACK_VERSION}")
    sources: dict[str, dict] = {}
    for i, s in enumerate(pack.get("sources") or []):
        k = s.get("key") or ""
        if not k or not s.get("name"):
            errs.append(f"source #{i}: key and name are required")
            continue
        if k in sources:
            errs.append(f"source {k}: duplicate key")
        sources[k] = s
        if s.get("kind") not in SOURCE_KINDS:
            errs.append(f"source {k}: kind must be one of {SOURCE_KINDS}")
        lic = (s.get("license") or "").upper()
        if (s.get("kind") == "wiktionary" or lic.startswith("CC")) and not (
            s.get("license") and s.get("attribution_text")
        ):
            errs.append(f"source {k}: a CC or Wiktionary source needs a licence and an attribution_text")
    seen: set[tuple[str, str, str]] = set()
    for i, e in enumerate(pack.get("entries") or []):
        tag = f"entry {e.get('lemma') or '#' + str(i)}"
        norm = normalize(e.get("lemma") or "")
        if not norm or len(norm) > 80:
            errs.append(f"{tag}: lemma is required (80 characters at most)")
            continue
        ident = (norm, e.get("pos") or "", e.get("sense_key") or "")
        if ident in seen:
            errs.append(f"{tag}: duplicate word, pos and sense")
        seen.add(ident)
        if (e.get("pos") or "") not in POS:
            errs.append(f"{tag}: pos must be one of {POS}")
        if not (e.get("origin_language") or "").strip():
            errs.append(f"{tag}: origin_language is required")
        status = e.get("status") or "unverified"
        if status not in STATUSES:
            errs.append(f"{tag}: status must be one of {STATUSES}")
            continue
        src = sources.get(e.get("source") or "")
        if e.get("source") and src is None:
            errs.append(f"{tag}: unknown source {e['source']!r}")
        v = e.get("verification") or {}
        if status == "verified":
            if src is None or not (e.get("source_ref") or "").strip():
                errs.append(f"{tag}: verified needs a source and a source_ref")
            elif src.get("kind") == "authored":
                errs.append(f"{tag}: a note cannot be verified by an 'authored' source (our own writing)")
            if v.get("method") not in METHODS:
                errs.append(f"{tag}: verification.method must be one of {METHODS}")
            if not (v.get("by") or "").strip():
                errs.append(f"{tag}: verification.by is required")
            if _when(v.get("at")) is None:
                errs.append(f"{tag}: verification.at must be an ISO date")
            if len((v.get("note") or "").strip()) < MIN_NOTE:
                errs.append(f"{tag}: verification.note must say what was compared (at least {MIN_NOTE} characters)")
        elif status == "disputed" and len((v.get("note") or "").strip()) < MIN_NOTE:
            errs.append(f"{tag}: a disputed entry needs verification.note saying what is disputed")
        elif status == "unverified" and (v.get("method") or v.get("by") or v.get("at")):
            errs.append(f"{tag}: an unverified entry must not carry verification evidence")
    return errs


def _when(value) -> datetime | None:
    try:
        return datetime.fromisoformat(value) if value else None
    except (TypeError, ValueError):
        return None


# ------------------------------------------------------------------ install
CONTENT_FIELDS = (
    "lemma", "sense_gloss", "origin_language", "root_word", "root_meaning", "development",
    "verification_status", "verification_method", "verified_by", "verified_at", "verification_note", "source_id", "source_ref",
)  # fmt: skip


def install(db: Session, pack: dict) -> dict:
    """Add or update entries from a validated pack. Never deletes, and never touches a verified row.

    Returns counts: sources, added, updated, unchanged, protected (verified rows left alone).
    """
    errs = validate_pack(pack)
    if errs:
        raise ValueError("Invalid etymology pack: " + "; ".join(errs[:5]))
    out = {"sources": 0, "added": 0, "updated": 0, "unchanged": 0, "protected": 0}
    src_ids: dict[str, int] = {}
    for s in pack.get("sources") or []:
        srow = repo.source_by_key(db, s["key"])
        vals = {
            "name": s["name"], "kind": s["kind"], "license": s.get("license") or "",
            "attribution_text": s.get("attribution_text") or "", "url": s.get("url") or "",
            "retrieved_at": _when(s.get("retrieved_at")), "notes": s.get("notes") or "",
        }  # fmt: skip
        if srow is None:
            srow = EtymologySource(key=s["key"], **vals)
            db.add(srow)
            out["sources"] += 1
        else:
            for name, value in vals.items():
                setattr(srow, name, value)
        db.flush()
        src_ids[s["key"]] = srow.id
    for e in pack.get("entries") or []:
        v = e.get("verification") or {}
        vals = {
            "lemma": e["lemma"].strip(), "sense_gloss": e.get("sense_gloss") or "", "origin_language": e["origin_language"].strip(),
            "root_word": e.get("root_word") or "", "root_meaning": e.get("root_meaning") or "", "development": e.get("development") or "",
            "verification_status": e.get("status") or "unverified", "verification_method": v.get("method"), "verified_by": v.get("by"),
            "verified_at": _when(v.get("at")), "verification_note": (v.get("note") or "").strip(),
            "source_id": src_ids.get(e.get("source") or ""), "source_ref": e.get("source_ref") or "",
        }  # fmt: skip
        ident = (normalize(e["lemma"]), e.get("pos") or "", e.get("sense_key") or "")
        row = repo.entry_by_identity(db, *ident)
        if row is None:
            db.add(EtymologyEntry(lemma_norm=ident[0], pos=ident[1], sense_key=ident[2], **vals))
            out["added"] += 1
        elif row.verification_status == "verified":
            out["protected"] += 1
        elif all(getattr(row, name) == value for name, value in vals.items()):
            out["unchanged"] += 1
        else:
            for name, value in vals.items():
                setattr(row, name, value)
            row.revision += 1
            row.updated_at = datetime.now()
            out["updated"] += 1
    db.flush()
    return out


# ------------------------------------------------------------------ lookup
def find_many(db: Session, words: Iterable[tuple[str, str | None, str | None]]) -> list[EtymologyNote | None]:
    """One note (or None) for each (word, pos, sense_key), in order, using a single query.

    Choice among a word's rows: the named sense, else the named pos, else the general row (pos and sense empty). If a word has
    several senses and nothing says which is meant, the answer is None: no guessing.
    """
    wants = [(normalize(w), pos or "", sense or "") for w, pos, sense in words]
    by_word: dict[str, list[EtymologyEntry]] = {}
    for e in repo.entries_for(db, (n for n, _, _ in wants if n)):
        by_word.setdefault(e.lemma_norm, []).append(e)
    return [_pick(by_word.get(n, []), pos, sense) if n else None for n, pos, sense in wants]


def find(db: Session, word: str, pos: str | None = None, sense_key: str | None = None) -> EtymologyNote | None:
    return find_many(db, [(word, pos, sense_key)])[0]


def _pick(rows: list[EtymologyEntry], pos: str, sense: str) -> EtymologyNote | None:
    if sense:
        hit = [r for r in rows if r.sense_key == sense and (not pos or r.pos in (pos, ""))]
        return _note(hit[0]) if hit else None
    general = [r for r in rows if r.pos == "" and r.sense_key == ""]
    if pos:
        exact = [r for r in rows if r.pos == pos and r.sense_key == ""]
        if exact:
            return _note(exact[0])
    if general:
        return _note(general[0])
    return _note(rows[0]) if len(rows) == 1 else None
