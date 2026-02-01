# https://just.systems/man/en/

set dotenv-load

python := ".venv/bin/python"
pip := ".venv/bin/pip"

default:
    @just --list

# Setup venv & install dev deps
setup:
    python3 -m venv .venv
    {{pip}} install --upgrade pip
    {{pip}} install -e ".[dev]"

# run dev server
dev:
    docker compose -f docker-compose.local.yml up --watch

# Ruff linter check
check:
    {{python}} -m ruff check app/
    {{python}} -m ruff format app/ --check

# Ruff format fix
fix:
    {{python}} -m ruff check app/ --fix
    {{python}} -m ruff format app/

# build docker
build tag="latest":
    docker build -t app:{{tag}} .

# docker-compose up
up:
    docker compose -f docker-compose.local.yml up --build

# docker-compose down
down:
    docker compose -f docker-compose.local.yml down

# create release tag & push (e.g. just release 1.0.0)
release version:
    git tag v{{version}}
    git push origin v{{version}}
