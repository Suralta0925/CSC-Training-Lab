"""Word-origin notes (Phase 1): schema, verification rules, install, lookup. Uses made-up sample rows, not shipped content."""

import copy
from datetime import datetime

import pytest
from app.models import EtymologyEntry, EtymologySource
from app.services import etymology as svc
from app.services import migrate, seed
from sqlalchemy import event, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

SOURCES = [
    {"key": "authored", "name": "Written for this project", "kind": "authored"},
    {
        "key": "ref-a",
        "name": "Reference A",
        "kind": "reference",
        "license": "All rights reserved",
        "url": "https://example.org/a",
    },
    {
        "key": "wikt",
        "name": "Wiktionary",
        "kind": "wiktionary",
        "license": "CC BY-SA 4.0",
        "attribution_text": "Etymology from Wiktionary contributors, CC BY-SA 4.0.",
    },
]
CHECK = {
    "method": "reference_checked",
    "by": "Vince",
    "at": "2027-01-02",
    "note": "Root and meaning match the entry in Reference A.",
}


def entry(lemma, **kw):
    base = {
        "lemma": lemma,
        "origin_language": "Latin",
        "root_word": "rootus",
        "root_meaning": "a sample root",
        "development": "Latin to English",
    }
    return {**base, "source": "authored", "source_ref": "", **kw}


def pack(*entries, sources=None):
    return {"version": 1, "sources": copy.deepcopy(sources or SOURCES), "entries": list(entries)}


@pytest.fixture()
def db(engine):
    with Session(engine) as s:
        yield s


# ------------------------------------------------------------------ schema
def test_migration_creates_tables_index_and_keeps_existing_rows(data_dir):
    from alembic import command
    from app.database import session as dbs
    from app.services.migrate import _config

    eng = dbs.make_engine(f"sqlite:///{data_dir / 'old.db'}")
    command.upgrade(_config(eng), "0004")
    with eng.begin() as c:
        c.execute(text("INSERT INTO subjects(code,name,description,examination_id) VALUES('A','Verbal','',1)"))
    assert migrate.upgrade(eng, data_dir / "old.db") is True
    with eng.connect() as c:
        assert c.execute(text("SELECT code FROM subjects")).scalar() == "A"
        names = {r[0] for r in c.execute(text("SELECT name FROM sqlite_master WHERE type='table'"))}
        assert {"etymology_sources", "etymology_entries"} <= names
        idx = c.execute(text("PRAGMA index_info(uq_etymology_word_sense)")).all()
        assert [r[2] for r in idx] == ["lemma_norm", "pos", "sense_key"]  # lookups by word use this index
        assert c.execute(text("PRAGMA index_list(etymology_entries)")).all()
    eng.dispose()


def test_downgrade_removes_only_the_etymology_tables(data_dir):
    from alembic import command
    from app.database import session as dbs
    from app.services.migrate import _config

    eng = dbs.make_engine(f"sqlite:///{data_dir / 'down.db'}")
    command.upgrade(_config(eng), "head")
    with eng.begin() as c:
        c.execute(text("INSERT INTO subjects(code,name,description,examination_id) VALUES('A','Verbal','',1)"))
    command.downgrade(_config(eng), "0004")
    with eng.connect() as c:
        assert c.execute(text("SELECT code FROM subjects")).scalar() == "A"
        assert not c.execute(text("SELECT name FROM sqlite_master WHERE name LIKE 'etymology%'")).all()
    eng.dispose()


def test_seeding_and_an_empty_table_leave_the_app_unchanged(seeded_engine):
    with Session(seeded_engine) as s:
        assert seed.ensure_seeded(s) is None
        assert svc.find(s, "benevolent") is None


# ------------------------------------------------------------------ database rules
def _entry_row(**kw):
    base = {"lemma_norm": "word", "lemma": "word", "origin_language": "Latin"}
    return EtymologyEntry(**{**base, **kw})


def test_database_rejects_a_verified_row_without_evidence(db):
    db.add(EtymologySource(key="s", name="S", kind="reference"))
    db.flush()
    sid = db.query(EtymologySource).one().id
    for bad in (
        {},  # nothing at all
        {"source_id": sid, "source_ref": "https://example.org/x"},  # a reference alone
        {"source_id": sid, "source_ref": "https://example.org/x", "verified_by": "V", "verified_at": datetime.now()},
        {
            "source_id": sid,
            "source_ref": "https://example.org/x",
            "verified_by": "V",
            "verified_at": datetime.now(),
            "verification_method": "owner_review",
        },
    ):
        with pytest.raises(IntegrityError):
            db.add(_entry_row(verification_status="verified", **bad))
            db.flush()
        db.rollback()
        db.add(EtymologySource(key="s", name="S", kind="reference"))
        db.flush()
        sid = db.query(EtymologySource).one().id
    db.add(
        _entry_row(
            verification_status="verified", source_id=sid, source_ref="https://example.org/x", verified_by="V",
            verified_at=datetime.now(), verification_method="owner_review", verification_note="Compared root and meaning.",
        )
    )  # fmt: skip
    db.flush()


def test_database_rejects_bad_status_method_language_and_duplicates(db):
    for bad in ({"verification_status": "certain"}, {"verification_method": "guess"}, {"origin_language": ""}):
        with pytest.raises(IntegrityError):
            db.add(_entry_row(**bad))
            db.flush()
        db.rollback()
    db.add(_entry_row())
    db.flush()
    db.add(_entry_row(sense_key="other"))  # a second sense of the same word needs no migration
    db.add(_entry_row(pos="v"))
    db.flush()
    with pytest.raises(IntegrityError):
        db.add(_entry_row())
        db.flush()


# ------------------------------------------------------------------ normalize
@pytest.mark.parametrize(
    ("raw", "want"),
    [
        ("Benevolent", "benevolent"),
        ("  naïve ", "naive"),
        ("Café", "cafe"),
        ("don’t", "don't"),
        ("well-known!", "well-known"),
        ("ice  cream", "ice cream"),
        ("", ""),
        ("???", ""),
    ],
)
def test_normalize(raw, want):
    assert svc.normalize(raw) == want


# ------------------------------------------------------------------ validation
def test_a_reference_alone_does_not_verify_an_entry():
    verified_no_check = pack(
        entry("alpha", status="verified", source="ref-a", source_ref="https://example.org/a/alpha")
    )
    errs = svc.validate_pack(verified_no_check)
    assert any("verification.method" in e for e in errs) and any("verification.by" in e for e in errs)
    assert any("verification.note" in e for e in errs)


def test_authored_text_cannot_verify_itself_and_unverified_must_not_claim_a_check():
    e = entry("alpha", status="verified", source="authored", source_ref="ours", verification=CHECK)
    assert any("authored" in x for x in svc.validate_pack(pack(e)))
    e2 = entry("beta", status="unverified", verification=CHECK)
    assert any("must not carry verification evidence" in x for x in svc.validate_pack(pack(e2)))


def test_valid_verified_disputed_and_unverified_entries_pass():
    good = pack(
        entry("alpha", status="verified", source="ref-a", source_ref="https://example.org/a/alpha", verification=CHECK),
        entry("beta"),
        entry(
            "gamma",
            status="disputed",
            verification={"note": "Sources disagree about whether the root is Latin or Greek."},
        ),
    )
    assert svc.validate_pack(good) == []


def test_pack_structure_rules():
    assert any("version" in e for e in svc.validate_pack({"version": 2}))
    assert any("duplicate" in e for e in svc.validate_pack(pack(entry("Alpha"), entry("alpha"))))
    assert any("unknown source" in e for e in svc.validate_pack(pack(entry("a1", source="nope"))))
    assert any("origin_language" in e for e in svc.validate_pack(pack(entry("a2", origin_language=" "))))
    assert any("pos" in e for e in svc.validate_pack(pack(entry("a3", pos="x"))))
    assert any("lemma" in e for e in svc.validate_pack(pack(entry("!!!"))))
    bad_src = [{"key": "w", "name": "Wiktionary", "kind": "wiktionary", "license": "CC BY-SA 4.0"}]  # no credit line
    assert any("attribution" in e for e in svc.validate_pack(pack(entry("a4", source="w"), sources=bad_src)))


def test_wiktionary_style_source_keeps_its_licence_and_credit(db):
    svc.install(db, pack(entry("alpha", source="wikt", source_ref="https://en.wiktionary.org/wiki/alpha")))
    note = svc.find(db, "alpha")
    assert note and note.source and note.source.license == "CC BY-SA 4.0" and "Wiktionary" in note.source.attribution
    assert note.status == "unverified" and not note.is_verified


# ------------------------------------------------------------------ install
def test_install_adds_is_idempotent_and_updates_unverified_rows(db):
    first = svc.install(db, pack(entry("alpha"), entry("beta")))
    assert first == {"sources": 3, "added": 2, "updated": 0, "unchanged": 0, "protected": 0}
    again = svc.install(db, pack(entry("alpha"), entry("beta")))
    assert again == {"sources": 0, "added": 0, "updated": 0, "unchanged": 2, "protected": 0}
    changed = svc.install(db, pack(entry("alpha", development="Latin, then French, then English")))
    assert changed["updated"] == 1
    row = db.query(EtymologyEntry).filter_by(lemma_norm="alpha").one()
    assert row.revision == 2 and row.development.startswith("Latin, then French")
    assert db.query(EtymologyEntry).count() == 2  # beta was not in the last pack and was not deleted


def test_install_never_changes_or_downgrades_a_verified_row(db):
    ok = entry("alpha", status="verified", source="ref-a", source_ref="https://example.org/a/alpha", verification=CHECK)
    svc.install(db, pack(ok))
    out = svc.install(db, pack(entry("alpha", root_word="changed"), sources=SOURCES))
    assert out["protected"] == 1 and out["updated"] == 0
    row = db.query(EtymologyEntry).filter_by(lemma_norm="alpha").one()
    assert row.verification_status == "verified" and row.root_word == "rootus"


def test_install_rejects_an_invalid_pack_and_writes_nothing(db):
    with pytest.raises(ValueError, match="Invalid etymology pack"):
        svc.install(db, pack(entry("alpha"), entry("beta", source="nope")))
    assert db.query(EtymologyEntry).count() == 0 and db.query(EtymologySource).count() == 0


# ------------------------------------------------------------------ lookup
def test_lookup_finds_by_normalized_word_and_reports_status(db):
    svc.install(
        db,
        pack(
            entry(
                "Naïve", status="verified", source="ref-a", source_ref="https://example.org/a/naive", verification=CHECK
            ),
            entry("beta"),
        ),
    )
    n = svc.find(db, "naive")
    assert (
        n and n.lemma == "Naïve" and n.is_verified and n.origin_language == "Latin" and n.source_ref.endswith("naive")
    )
    b = svc.find(db, " BETA ")
    assert b and b.status == "unverified" and not b.is_verified
    assert svc.find(db, "missing") is None and svc.find(db, "") is None


def test_lookup_handles_several_senses_without_guessing(db):
    svc.install(
        db,
        pack(
            entry("bear", pos="v", sense_key="carry", sense_gloss="to carry", origin_language="Old English"),
            entry("bear", pos="n", sense_key="animal", sense_gloss="the animal", origin_language="Old English"),
        ),
    )
    assert svc.find(db, "bear") is None  # two senses, nothing says which
    assert svc.find(db, "bear", sense_key="animal").sense_gloss == "the animal"
    assert svc.find(db, "bear", sense_key="carry").sense_gloss == "to carry"
    assert svc.find(db, "bear", sense_key="unknown") is None
    svc.install(db, pack(entry("bear", origin_language="Old English", development="general note")))
    assert svc.find(db, "bear").development == "general note"  # the general row answers when no sense is named
    assert svc.find(db, "bear", pos="v").development == "general note"


def test_lookup_prefers_the_matching_pos_and_returns_a_single_row_regardless(db):
    svc.install(
        db,
        pack(entry("pitch", pos="v", root_word="pikken"), entry("solo", pos="a"), entry("pitch", root_word="general")),
    )
    assert svc.find(db, "pitch", pos="v").root_word == "pikken"
    assert svc.find(db, "pitch", pos="n").root_word == "general"
    assert svc.find(db, "solo").lemma == "solo"  # the only row: no other sense to confuse it with


def test_find_many_uses_one_query_and_keeps_order(db):
    svc.install(db, pack(entry("alpha"), entry("beta"), entry("gamma")))
    seen: list[str] = []
    bind = db.get_bind()

    def count(conn, cursor, statement, *a):
        if "etymology_entries" in statement:
            seen.append(statement)

    event.listen(bind, "before_cursor_execute", count)
    try:
        out = svc.find_many(
            db, [("gamma", None, None), ("nope", None, None), ("alpha", None, None), ("Beta", "a", None)]
        )
    finally:
        event.remove(bind, "before_cursor_execute", count)
    assert [o.lemma if o else None for o in out] == ["gamma", None, "alpha", "beta"]
    assert len(seen) == 1 and "IN" in seen[0]
