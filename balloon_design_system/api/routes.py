"""FastAPI route handlers."""

from __future__ import annotations

import logging

from fastapi import APIRouter, HTTPException

from api.models import GenerateRequest, GenerateResponse
from api.services import GenerationService

LOGGER = logging.getLogger(__name__)

router = APIRouter()
generation_service = GenerationService()


@router.get("/health")
def health() -> dict[str, str]:
    """Return service health."""

    return {"status": "ok"}


@router.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest) -> GenerateResponse:
    """Generate a balloon recipe through the service layer."""

    try:
        return generation_service.generate(request)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        LOGGER.exception("Generation failed")
        raise HTTPException(status_code=500, detail="Generation failed") from exc
