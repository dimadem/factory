from typing import Literal

from fastapi import APIRouter, Query, Request
from pydantic import BaseModel, Field

router = APIRouter(tags=["Sentiment"])


class SentimentResponse(BaseModel):
    """Результат анализа тональности."""

    text: str = Field(examples=["I love this product"])
    label: Literal["POSITIVE", "NEGATIVE"] = Field(
        description="Тональность текста", examples=["POSITIVE"]
    )
    score: float = Field(
        ge=0, le=1, description="Уверенность модели (0-1)", examples=[0.9998]
    )


@router.post("/sentiment", response_model=SentimentResponse)
async def sentiment(
    request: Request,
    text: str = Query(
        description="Текст для анализа",
        min_length=1,
        max_length=512,
        examples=["I love this product", "This is terrible"],
    ),
):
    """
    Анализ тональности текста.

    Возвращает **POSITIVE** или **NEGATIVE** с confidence score.
    """
    result = request.app.state.model(text)[0]
    return SentimentResponse(
        text=text,
        label=result["label"],
        score=round(result["score"], 4),
    )
