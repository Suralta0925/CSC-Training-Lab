import sqlite3

import pytest
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Question, QuestionCategory, Subject
from app.services import backup, migrate


def test_foreign_keys_enforced(engine):
    with Session(engine) as s, pytest.raises(IntegrityError):
        s.add(QuestionCategory(subject_id=999, topic_code="A1", topic_name="x", name="x", leaf_key="A1/x"))
        s.commit()


def test_unique_constraints(engine):
    with Session(engine) as s:
        s.add(Subject(code="A", name="Verbal")); s.commit()
        s.add(Subject(code="A", name="Dup"))
        with pytest.raises(IntegrityError):
            s.commit()


def test_health_and_settings_roundtrip(client):
    h = client.get("/api/health").json()
    assert h["status"] == "ok" and "available" in h["wordnet"]
    assert client.put("/api/settings", json={"values": {"theme": "dark", "n": 5}}).json() == {"theme": "dark", "n": 5}
    assert client.get("/api/settings").json()["n"] == 5


def test_migration_is_idempotent_and_keeps_data(engine, data_dir):
    with Session(engine) as s:
        s.add(Subject(code="B", name="Numerical")); s.commit()
    assert migrate.upgrade(engine, data_dir / "csc_training.db") is False
    with Session(engine) as s:
        assert s.query(Subject).count() == 1


def test_backup_and_restore_preserves_history(client, engine, data_dir):
    with Session(engine) as s:
        s.add(Subject(code="C", name="Analytical")); s.commit()
    name = client.post("/api/backups").json()["name"]
    with Session(engine) as s:
        s.query(Subject).delete(); s.commit()
        assert s.query(Subject).count() == 0
    r = client.post("/api/backups/restore", json={"name": name})
    assert r.status_code == 200 and r.json()["safety_copy"].endswith(".db")
    with Session(engine) as s:
        assert [x.code for x in s.query(Subject)] == ["C"]


def test_restore_rejects_bad_files(client, data_dir):
    assert client.post("/api/backups/restore", json={"name": "../evil.db"}).status_code == 400
    assert client.post("/api/backups/restore", json={"name": "missing.db"}).status_code == 404
    bad = backup.config.backups_dir() / "junk.db"
    bad.write_bytes(b"not a database")
    assert client.post("/api/backups/restore", json={"name": "junk.db"}).status_code == 400


def test_data_survives_restart(data_dir):
    from app.database import session as dbs
    url = f"sqlite:///{data_dir / 'csc_training.db'}"
    e1 = dbs.make_engine(url); migrate.upgrade(e1)
    with Session(e1) as s:
        s.add(Subject(code="D", name="GI")); s.commit()
    e1.dispose()
    e2 = dbs.make_engine(url); migrate.upgrade(e2, data_dir / "csc_training.db")
    with Session(e2) as s:
        assert s.query(Subject).count() == 1
    assert e2.connect().execute(text("PRAGMA foreign_keys")).scalar() == 1
