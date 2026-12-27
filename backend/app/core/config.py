"""Runtime configuration. The database lives outside the source tree (data/ by default)."""

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]


def data_dir() -> Path:
    d = Path(os.environ.get("CSC_DATA_DIR", REPO_ROOT / "data")).expanduser()
    d.mkdir(parents=True, exist_ok=True)
    return d


def db_path() -> Path:
    return data_dir() / "csc_training.db"


def db_url() -> str:
    return os.environ.get("CSC_DATABASE_URL", f"sqlite:///{db_path()}")


def backups_dir() -> Path:
    d = data_dir() / "backups"
    d.mkdir(parents=True, exist_ok=True)
    return d
