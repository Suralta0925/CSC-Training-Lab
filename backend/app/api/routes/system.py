from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_engine, get_session
from app.repositories import settings as settings_repo
from app.schemas.common import RestoreIn, SettingsIn
from app.schemas.common import ResetIn
from app.services import backup, userdata, wordnet_status

router = APIRouter(prefix="/api")


@router.get("/health")
def health(db: Session = Depends(get_session)):
    db.execute(__import__("sqlalchemy").text("SELECT 1"))
    return {"status": "ok", "database": "ok", "wordnet": wordnet_status.status()}


@router.get("/settings")
def get_settings(db: Session = Depends(get_session)):
    return settings_repo.get_all(db)


@router.put("/settings")
def put_settings(body: SettingsIn, db: Session = Depends(get_session)):
    for k, v in body.values.items():
        settings_repo.put(db, k, v)
    return settings_repo.get_all(db)


@router.get("/backups")
def backups():
    return backup.list_backups()


@router.post("/backups")
def make_backup():
    return {"name": backup.create_backup().name}


@router.post("/backups/restore")
def restore(body: RestoreIn):
    get_engine().dispose()
    try:
        safety = backup.restore_backup(body.name)
    except FileNotFoundError:
        raise HTTPException(404, "Backup not found")
    except ValueError as e:
        raise HTTPException(400, str(e))
    return {"restored": body.name, "safety_copy": safety.name}


@router.get("/export")
def export_data(db: Session = Depends(get_session)):
    return userdata.export_all(db)


@router.post("/progress/reset")
def reset_progress(body: ResetIn, db: Session = Depends(get_session)):
    """Deletes the learner's history. A backup is taken first so it can be undone with a restore."""
    if body.confirm != "RESET":
        raise HTTPException(400, "Type RESET to confirm.")
    safety = backup.create_backup(label="before_reset")
    return {**userdata.reset_progress(db), "backup": safety.name}
