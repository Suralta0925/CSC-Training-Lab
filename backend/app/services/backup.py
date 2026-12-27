"""Backup and restore using SQLite's online backup API (safe while the database is open)."""

import sqlite3
from datetime import datetime
from pathlib import Path

from app.core import config

REQUIRED_TABLES = {"subjects", "question_categories", "exam_sessions", "alembic_version"}


def create_backup(db_file: Path | None = None, label: str = "manual") -> Path:
    src = Path(db_file or config.db_path())
    dest = config.backups_dir() / f"csc_{datetime.now():%Y%m%d_%H%M%S_%f}_{label}.db"
    with sqlite3.connect(src) as a, sqlite3.connect(dest) as b:
        a.backup(b)
    b.close()
    a.close()
    return dest


def list_backups() -> list[dict]:
    return [
        {"name": p.name, "bytes": p.stat().st_size, "modified": datetime.fromtimestamp(p.stat().st_mtime).isoformat()}
        for p in sorted(config.backups_dir().glob("*.db"), reverse=True)
    ]


def verify(path: Path) -> None:
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        ok = con.execute("PRAGMA integrity_check").fetchone()[0]
        tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        con.close()
    except sqlite3.DatabaseError as e:
        raise ValueError(f"Not a valid SQLite database: {e}") from e
    if ok != "ok":
        raise ValueError("Backup failed the integrity check")
    if not tables >= REQUIRED_TABLES:
        raise ValueError("File is not a CSC Training Lab backup (missing tables)")


def restore_backup(name: str, db_file: Path | None = None) -> Path:
    """Restore a named backup. A safety copy of the current database is taken first."""
    if Path(name).name != name or not name.endswith(".db"):
        raise ValueError("Invalid backup name")
    src = config.backups_dir() / name
    if not src.is_file():
        raise FileNotFoundError(name)
    verify(src)
    target = Path(db_file or config.db_path())
    safety = create_backup(target, "before_restore") if target.exists() else None
    with sqlite3.connect(src) as a, sqlite3.connect(target) as b:
        a.backup(b)
    a.close()
    b.close()
    return safety or src
