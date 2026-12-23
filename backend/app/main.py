from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import system
from app.core import config
from sqlalchemy.orm import Session

from app.database.session import get_engine
from app.services import migrate, seed


@asynccontextmanager
async def lifespan(_: FastAPI):
    engine = get_engine()
    migrate.upgrade(engine, config.db_path() if str(engine.url).startswith("sqlite:///") else None)
    with Session(engine) as db:
        seed.ensure_seeded(db)
        db.commit()
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="CSC Training Lab", lifespan=lifespan)
    app.include_router(system.router)
    return app


app = create_app()
