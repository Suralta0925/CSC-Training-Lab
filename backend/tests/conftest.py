import shutil
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import session as dbs  # noqa: E402
from app.main import create_app  # noqa: E402
from app.services import migrate, seed  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402


@pytest.fixture()
def data_dir(tmp_path, monkeypatch):
    monkeypatch.setenv("CSC_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("CSC_DATABASE_URL", raising=False)
    return tmp_path


@pytest.fixture()
def engine(data_dir):
    eng = dbs.make_engine(f"sqlite:///{data_dir / 'csc_training.db'}")
    dbs.set_engine(eng)
    migrate.upgrade(eng)
    yield eng
    eng.dispose()


@pytest.fixture(scope="session")
def seeded_template(tmp_path_factory):
    """A migrated and seeded database built once per test run; every test that needs the full catalogue copies it."""
    path = tmp_path_factory.mktemp("template") / "csc_training.db"
    eng = dbs.make_engine(f"sqlite:///{path}")
    migrate.upgrade(eng)
    with Session(eng) as db:
        seed.ensure_seeded(db)
        db.commit()
    eng.dispose()
    return path


@pytest.fixture()
def seeded_engine(data_dir, seeded_template):
    """Like `engine`, but already seeded (a file copy instead of a fresh migrate and seed)."""
    shutil.copy(seeded_template, data_dir / "csc_training.db")
    eng = dbs.make_engine(f"sqlite:///{data_dir / 'csc_training.db'}")
    dbs.set_engine(eng)
    yield eng
    eng.dispose()


@pytest.fixture()
def client(seeded_engine):
    with TestClient(create_app()) as c:
        yield c
