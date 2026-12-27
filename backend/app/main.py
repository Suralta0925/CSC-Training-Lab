import threading
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.api.routes import catalog, exam, system
from app.core import config
from app.database.session import get_engine
from app.generators import analytical, numerical, verbal
from app.services import migrate, seed


@asynccontextmanager
async def lifespan(_: FastAPI):
    numerical.register_all()
    analytical.register_all()
    if verbal.register_all():  # WordNet generators only when the local corpus is installed
        threading.Thread(
            target=lambda: __import__("app.generators.verbal.lexicon", fromlist=["get"]).get(), daemon=True
        ).start()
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
    _serve_frontend(app)
    return app


def frontend_dist() -> Path:
    return Path(__file__).resolve().parents[2] / "frontend" / "dist"


def _serve_frontend(app: FastAPI) -> None:
    """Serve the built React app (with SPA fallback) when frontend/dist exists."""
    dist = frontend_dist()
    if not (dist / "index.html").is_file():
        return

    @app.get("/{path:path}", include_in_schema=False)
    def spa(path: str):
        if path.startswith("api/"):
            raise HTTPException(404, "Not found")
        target = (dist / path).resolve()
        if path and target.is_file() and dist.resolve() in target.parents:
            return FileResponse(target)
        return FileResponse(dist / "index.html")


app = create_app()
