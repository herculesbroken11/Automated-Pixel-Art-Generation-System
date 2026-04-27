"""FastAPI application entry point."""

from __future__ import annotations

from fastapi import FastAPI

from api.routes import router


def create_app() -> FastAPI:
    """Create the FastAPI app."""

    app = FastAPI(
        title="Balloon Design System API",
        description="Thin orchestration API for the local balloon recipe engine.",
        version="0.1.0",
    )
    app.include_router(router)
    return app


app = create_app()
