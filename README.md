# pviews-counter

Views counter service.

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- Redis (only to run the app — the test suite uses an in-memory fake)

## Setup

```bash
uv sync
cp .env.example .env  # adjust as needed
```

## Run

```bash
uv run python run.py
```

## Test

```bash
uv run pytest
```

## Type checking

```bash
uv run mypy .
```

## Configuration

Environment variables (see `.env.example`):

- `HOST`, `PORT` — bind address for the server
- `REDIS_HOST`, `REDIS_PORT`, `REDIS_DB`, `REDIS_PASSWORD` — Redis connection

