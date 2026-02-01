"""
Загрузчик моделей.
Модели кэшируются в /app/model_cache (persistent volume).
"""

import os

os.environ["HF_HOME"] = "/app/model_cache"

MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"


def _login_huggingface() -> None:
    """Авторизация в HuggingFace для gated моделей (опционально)."""
    token = os.getenv("HF_TOKEN")
    if token:
        from huggingface_hub import login

        login(token=token, add_to_git_credential=False)


def load_model():
    """Загружает модель sentiment analysis при старте приложения."""
    from transformers import pipeline

    _login_huggingface()

    return pipeline("sentiment-analysis", model=MODEL_NAME)  # type: ignore[call-overload]
