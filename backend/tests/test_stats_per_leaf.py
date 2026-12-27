"""Audit finding F1: the same question content under two leaves keeps a separate review history in each leaf."""

from datetime import datetime, timedelta

from app.models import QuestionCategory, QuestionStat
from app.services import progress
from sqlalchemy import select
from sqlalchemy.orm import Session


def _two_leaves(db):
    ids = {
        k: db.scalar(select(QuestionCategory.id).where(QuestionCategory.leaf_key == k))
        for k in ("B1/Fractions/Proper fractions", "B1/Fractions/Improper fractions")
    }
    return ids["B1/Fractions/Proper fractions"], ids["B1/Fractions/Improper fractions"]


def test_identical_content_has_one_statistic_row_per_leaf(engine, client):
    now = datetime(2026, 12, 25, 9, 0)
    with Session(engine) as db:
        a, b = _two_leaves(db)
        progress.apply_attempt(db, a, "samehash", 1, False, now)  # missed under leaf A
        progress.apply_attempt(db, b, "samehash", 1, True, now + timedelta(minutes=5))  # right under leaf B
        db.commit()
        rows = {
            r.category_id: r for r in db.scalars(select(QuestionStat).where(QuestionStat.content_hash == "samehash"))
        }
        assert set(rows) == {a, b}
        assert rows[a].ever_wrong and rows[a].attempts == 1 and rows[a].due_at == now
        assert not rows[b].ever_wrong and rows[b].attempts == 1 and rows[b].correct == 1 and rows[b].due_at is None


def test_second_attempt_updates_only_its_own_leaf(engine, client):
    now = datetime(2026, 12, 25, 9, 0)
    with Session(engine) as db:
        a, b = _two_leaves(db)
        progress.apply_attempt(db, a, "h2", 1, False, now)
        progress.apply_attempt(db, b, "h2", 1, False, now)
        progress.apply_attempt(db, a, "h2", 1, True, now + timedelta(days=1))
        db.commit()
        ra, rb = (
            db.scalar(select(QuestionStat).where(QuestionStat.category_id == c, QuestionStat.content_hash == "h2"))
            for c in (a, b)
        )
        assert ra.attempts == 2 and ra.last_ok and ra.due_at is not None
        assert rb.attempts == 1 and not rb.last_ok and rb.due_at == now


def test_migration_0003_keeps_existing_rows(tmp_path):
    """An 0002 database with data upgrades to 0003 without losing rows; the old constraint is replaced."""
    import sqlite3
    from pathlib import Path

    import app
    from alembic import command
    from alembic.config import Config

    root = Path(app.__file__).resolve().parent.parent
    db = tmp_path / "old.db"
    cfg = Config(str(root / "alembic.ini"))
    cfg.set_main_option("script_location", str(root / "alembic"))
    cfg.set_main_option("sqlalchemy.url", f"sqlite:///{db}")
    command.upgrade(cfg, "0002")
    con = sqlite3.connect(db)
    con.execute("INSERT INTO subjects (id, code, name, description) VALUES (1, 'B', 'Numerical', '')")
    con.execute(
        "INSERT INTO question_categories (id, subject_id, topic_code, topic_name, name, leaf_key) VALUES "
        "(1, 1, 'B1', 'Arithmetic', 'One', 'B1/x/One'), (2, 1, 'B1', 'Arithmetic', 'Two', 'B1/x/Two')"
    )
    con.execute(
        "INSERT INTO question_stats (content_hash, category_id, attempts, correct, ever_wrong, last_ok, streak, first_ok, difficulty, days_json) "
        "VALUES ('h1', 1, 2, 1, 1, 0, 0, 0, 2, '[]'), ('h2', 2, 1, 1, 0, 1, 1, 1, 1, '[]')"
    )
    con.commit()
    con.close()
    command.upgrade(cfg, "0003")
    con = sqlite3.connect(db)
    rows = con.execute(
        "SELECT content_hash, category_id, attempts, difficulty FROM question_stats ORDER BY id"
    ).fetchall()
    assert rows == [("h1", 1, 2, 2), ("h2", 2, 1, 1)]
    con.execute(
        "INSERT INTO question_stats (content_hash, category_id, attempts, correct, ever_wrong, last_ok, streak, first_ok, difficulty) VALUES ('h1', 2, 1, 0, 1, 0, 0, 0, 1)"
    )  # same hash, other leaf: allowed
    try:
        con.execute(
            "INSERT INTO question_stats (content_hash, category_id, attempts, correct, ever_wrong, last_ok, streak, first_ok, difficulty) VALUES ('h1', 2, 1, 0, 1, 0, 0, 0, 1)"
        )
        raised = False
    except sqlite3.IntegrityError:
        raised = True
    assert raised
    idx = {r[1] for r in con.execute("PRAGMA index_list(question_stats)")}
    assert {"ix_question_stats_category_id", "ix_question_stats_due_at"} <= idx
