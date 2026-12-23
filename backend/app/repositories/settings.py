from sqlalchemy.orm import Session

from app.models import ApplicationSetting


def get_all(db: Session) -> dict:
    return {s.key: s.value_json for s in db.query(ApplicationSetting)}


def put(db: Session, key: str, value) -> None:
    row = db.get(ApplicationSetting, key)
    if row:
        row.value_json = value
    else:
        db.add(ApplicationSetting(key=key, value_json=value))
