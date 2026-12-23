import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import session as dbs  # noqa: E402
from app.main import create_app  # noqa: E402
from app.services import migrate  # noqa: E402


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


@pytest.fixture()
def client(engine):
    with TestClient(create_app()) as c:
        yield c
