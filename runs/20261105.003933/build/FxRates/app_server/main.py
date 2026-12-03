"""FastAPI application factory. Served as ``uvicorn app_server.main:app``.

Routes are defined in ``app_server.routes``; each call attaches them to a new application.
"""

from __future__ import annotations

from fastapi import FastAPI

from app_server.routes import router


def create_app() -> FastAPI:
    """Return a new FastAPI application. Each call builds a separate instance."""
    application = FastAPI(title="fxrates")
    application.include_router(router)
    return application


app = create_app()
