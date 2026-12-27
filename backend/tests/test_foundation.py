
import pytest
from app.models import ApplicationSetting, QuestionCategory, Subject
from app.services import backup, migrate
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session


def test_foreign_keys_enforced(engine):
    with Session(engine) as s, pytest.raises(IntegrityError):
        s.add(QuestionCategory(subject_id=999, topic_code="A1", topic_name="x", name="x", leaf_key="A1/x"))
        s.commit()


def test_unique_constraints(engine):
    with Session(engine) as s:
        s.add(Subject(code="A", name="Verbal"))
        s.commit()
        s.add(Subject(code="A", name="Dup"))
        with pytest.raises(IntegrityError):
            s.commit()


def test_health_and_settings_roundtrip(client):
    h = client.get("/api/health").json()
    assert h["status"] == "ok" and "available" in h["wordnet"]
    out = client.put("/api/settings", json={"values": {"theme": "dark", "n": 5}}).json()
    assert out["theme"] == "dark" and out["n"] == 5
    assert client.get("/api/settings").json()["n"] == 5


def test_migration_is_idempotent_and_keeps_data(engine, data_dir):
    with Session(engine) as s:
        s.add(Subject(code="B", name="Numerical"))
        s.commit()
    assert migrate.upgrade(engine, data_dir / "csc_training.db") is False
    with Session(engine) as s:
        assert s.query(Subject).count() == 1


def test_backup_and_restore_preserves_history(client, engine, data_dir):
    client.put("/api/settings", json={"values": {"keep": "me"}})
    name = client.post("/api/backups").json()["name"]
    client.put("/api/settings", json={"values": {"keep": "changed"}})
    r = client.post("/api/backups/restore", json={"name": name})
    assert r.status_code == 200 and r.json()["safety_copy"].endswith(".db")
    with Session(engine) as s:
        assert s.get(ApplicationSetting, "keep").value_json == "me"


def test_restore_rejects_bad_files(client, data_dir):
    assert client.post("/api/backups/restore", json={"name": "../evil.db"}).status_code == 400
    assert client.post("/api/backups/restore", json={"name": "missing.db"}).status_code == 404
    bad = backup.config.backups_dir() / "junk.db"
    bad.write_bytes(b"not a database")
    assert client.post("/api/backups/restore", json={"name": "junk.db"}).status_code == 400


def test_data_survives_restart(data_dir):
    from app.database import session as dbs

    url = f"sqlite:///{data_dir / 'csc_training.db'}"
    e1 = dbs.make_engine(url)
    migrate.upgrade(e1)
    with Session(e1) as s:
        s.add(Subject(code="D", name="GI"))
        s.commit()
    e1.dispose()
    e2 = dbs.make_engine(url)
    migrate.upgrade(e2, data_dir / "csc_training.db")
    with Session(e2) as s:
        assert s.query(Subject).count() == 1
    assert e2.connect().execute(text("PRAGMA foreign_keys")).scalar() == 1


def test_upgrade_from_v1_keeps_existing_rows(data_dir):
    """Simulates a user's existing database at revision 0001, then applies the newer migration."""
    from alembic import command
    from app.database import session as dbs
    from app.services.migrate import _config

    eng = dbs.make_engine(f"sqlite:///{data_dir / 'old.db'}")
    command.upgrade(_config(eng), "0001")
    with eng.begin() as c:
        c.execute(text("INSERT INTO subjects(code,name,description) VALUES('A','Verbal','')"))
        c.execute(
            text(
                "INSERT INTO question_categories(subject_id,topic_code,topic_name,name,leaf_key) VALUES(1,'A1','t','n','A1/n')"
            )
        )
        c.execute(
            text(
                "INSERT INTO question_stats(content_hash,category_id,attempts,correct,ever_wrong,last_ok,streak) VALUES('h',1,4,3,1,1,2)"
            )
        )
    assert migrate.upgrade(eng, data_dir / "old.db") is True
    with eng.connect() as c:
        row = c.execute(text("SELECT attempts, correct, streak, first_ok, difficulty FROM question_stats")).one()
    assert tuple(row) == (4, 3, 2, 0, 1)
    assert any("before_migration" in b["name"] for b in backup.list_backups())


def test_spa_fallback_and_api_404(client, tmp_path, monkeypatch):
    from app import main
    from fastapi.testclient import TestClient

    (tmp_path / "assets").mkdir()
    (tmp_path / "index.html").write_text("<html>app</html>")
    (tmp_path / "assets" / "a.js").write_text("x=1")
    monkeypatch.setattr(main, "frontend_dist", lambda: tmp_path)
    with TestClient(main.create_app()) as c:
        assert c.get("/").text == "<html>app</html>"
        assert c.get("/practice/deep/link").text == "<html>app</html>"
        assert c.get("/assets/a.js").text == "x=1"
        assert c.get("/api/nope").status_code == 404
        assert c.get("/../../etc/passwd").text == "<html>app</html>"
        assert c.get("/api/health").json()["status"] == "ok"
