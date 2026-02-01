# Project Context

## Stack & Versions

- **Python**: 3.11
- **FastAPI**: 0.128.0
- **Uvicorn**: 0.40.0
- **Transformers**: 5.0.0
- **PyTorch**: 2.10.0
- **Ruff**: 0.14.14 (dev)

> Для получения актуальной документации по библиотекам используй **Context7 MCP**.
> Перед внесением изменений сверяйся с документацией через `mcp__context7__query-docs`.

## Just Commands

```bash
just              # Показать все доступные команды
just setup        # Создать venv и установить dev зависимости
just dev          # Запустить dev сервер с hot reload (localhost:8787)
just check        # Проверить код: ruff check + format --check
just fix          # Исправить код: ruff check --fix + format
just build        # Собрать Docker образ (app:latest)
just up           # Запустить docker-compose (локальная разработка)
just down         # Остановить docker-compose
just release X.X.X  # Создать git tag vX.X.X и push (триггерит CI/CD)
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app
│   ├── models.py        # Загрузка ML моделей
│   └── routers/
│       ├── __init__.py
│       ├── health.py    # Health check
│       └── sentiment.py # Sentiment analysis эндпоинты
├── .github/
│   └── workflows/
│       └── release.yml  # CI/CD: build → GHCR → GitHub Release → deploy
├── Dockerfile           # Production образ
├── docker-compose.local.yml  # Локальная разработка с hot reload
├── pyproject.toml       # Зависимости и настройки ruff
├── justfile             # Команды разработки
└── README.md
```
