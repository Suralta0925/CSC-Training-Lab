from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import catalog, exam, system
from app.core import config
from sqlalchemy.orm import Session

from app.database.session import get_engine
from app.generators import numerical
from app.services import migrate, seed


@asynccontextmanager
async def lifespan(_: FastAPI):
    numerical.register_all()
    engine = get_engine()
    migrate.upgrade(engine, config.db_path() if str(engine.url).startswith("sqlite:///") else None)
    with Session(engine) as db:
        seed.ensure_seeded(db)
        db.commit()
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="CSC Training Lab", lifespan=lifespan)
    app.include_router(system.router)
    app.include_router(catalog.router)
    app.include_router(exam.router)
    return app


app = create_app()
