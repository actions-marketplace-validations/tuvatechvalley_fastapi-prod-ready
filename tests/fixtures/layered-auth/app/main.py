from typing import Annotated

from fastapi import Depends, FastAPI, Response
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db import get_session
from app.security import require_service_key
from app.web import open_files, panel
from app.web.public import router as public_router


def create_app() -> FastAPI:
    app = FastAPI()

    # DECOY: dependency-free liveness next to a DB-backed readiness route.
    @app.get("/health", response_model=dict)
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/health/ready", response_model=dict)
    def ready(response: Response, session: Annotated[Session, Depends(get_session)]) -> dict[str, str]:
        try:
            session.execute(text("select 1"))
        except Exception:
            response.status_code = 503
            return {"status": "down"}
        return {"status": "ok"}

    guarded = [Depends(require_service_key)]
    app.include_router(public_router, dependencies=guarded)
    app.include_router(panel.router)
    app.include_router(open_files.router)
    return app


app = create_app()
