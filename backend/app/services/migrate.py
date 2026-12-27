"""Apply Alembic migrations. Existing data is never dropped; a backup is taken before any upgrade."""

from pathlib import Path

from alembic import command
from alembic.config import Config
from alembic.runtime.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import Engine

from app.services import backup

BACKEND = Path(__file__).resolve().parents[2]


def _config(engine: Engine) -> Config:
    cfg = Config(str(BACKEND / "alembic.ini"))
    cfg.set_main_option("script_location", str(BACKEND / "alembic"))
    cfg.attributes["connection"] = engine
    return cfg


def pending(engine: Engine) -> bool:
    script = ScriptDirectory.from_config(_config(engine))
    with engine.connect() as c:
        return MigrationContext.configure(c).get_current_revision() != script.get_current_head()


def upgrade(engine: Engine, db_file: Path | None = None) -> bool:
    """Returns True if migrations were applied."""
    if not pending(engine):
        return False
    with engine.connect() as c:
        has_data = MigrationContext.configure(c).get_current_revision() is not None
    if has_data and db_file and Path(db_file).exists():
        backup.create_backup(db_file, "before_migration")
    command.upgrade(_config(engine), "head")
    return True
