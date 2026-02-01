import os
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.models import load_model
from app.routers import health_router, sentiment_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Загружает модель при старте."""
    app.state.model = load_model()

    port = os.getenv("DEV_PORT", "8787")
    print(f"\n  Server: http://localhost:{port}", flush=True)
    print(f"  Docs:   http://localhost:{port}/docs\n", flush=True)

    yield


app = FastAPI(
    title="Sentiment API",
    version="1.0.0",
    description="API для анализа тональности текста. Использует DistilBERT модель.",
    lifespan=lifespan,
)

app.include_router(health_router)
app.include_router(sentiment_router)
