from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["System"])


class HealthResponse(BaseModel):
    """Статус сервиса."""

    status: Literal["ok"] = "ok"


@router.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse()
