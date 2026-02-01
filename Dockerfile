FROM python:3.11-slim

WORKDIR /app

ENV MODEL_CACHE_DIR=/app/model_cache

COPY pyproject.toml .
COPY app ./app
RUN pip install --no-cache-dir .
RUN mkdir -p $MODEL_CACHE_DIR

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
