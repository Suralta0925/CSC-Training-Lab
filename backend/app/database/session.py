from collections.abc import Iterator

from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.core import config


def make_engine(url: str | None = None) -> Engine:
    engine = create_engine(url or config.db_url(), connect_args={"check_same_thread": False})

    @event.listens_for(engine, "connect")
    def _pragmas(dbapi_conn, _):  # foreign keys are off by default in SQLite
        cur = dbapi_conn.cursor()
        cur.execute("PRAGMA foreign_keys=ON")
        cur.execute("PRAGMA journal_mode=WAL")
        cur.close()

    return engine


_engine: Engine | None = None
_Session: sessionmaker[Session] | None = None


def get_engine() -> Engine:
    global _engine, _Session
    if _engine is None:
        _engine = make_engine()
        _Session = sessionmaker(_engine, expire_on_commit=False)
    return _engine


def set_engine(engine: Engine) -> None:
    """Used by tests to point the app at a temporary database."""
    global _engine, _Session
    _engine = engine
    _Session = sessionmaker(engine, expire_on_commit=False)


def get_session() -> Iterator[Session]:
    get_engine()
    assert _Session is not None
    with _Session() as session:
        try:
            yield session
            session.commit()  # one transaction per request
        except Exception:
            session.rollback()
            raise
