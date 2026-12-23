# Audio Analysis Service

Upload audio files, analyze them in a background worker (tempo, beats, spectral features, energy), and serve the results to a browser visualizer.

> **Status:** Week 1 — FastAPI plus PostgreSQL in Docker Compose. See the roadmap below.

## Tech stack (planned)

| Layer           | Choice                           |
| --------------- | -------------------------------- |
| API             | Python, FastAPI                  |
| Database        | PostgreSQL                       |
| File storage    | AWS S3 (presigned uploads)       |
| Background jobs | Queue (e.g. SQS) + Python worker |
| Front end       | React + TypeScript               |
| Infra           | Docker, GitHub Actions CI, AWS   |

## Project layout

```
alembic/             # versions, env.py
app/
  main.py            # create_app() factory, registers routers
  core/config.py     # settings from environment variables / .env
  api/router.py      # collects versioned (/api/v1) routes
  api/routes/        # one module per feature (health, uploads, tracks, ...)
  db/                # engine, sessions, Base
  models/            # table models
tests/               # pytest tests, using FastAPI's in-memory TestClient
alembic.ini
compose.yaml         # Postgres service for local development
```

## Running locally

Requires Python 3.11+ and Docker Desktop.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
copy .env.example .env
docker compose up -d
docker compose ps   # Confirm db is healthy before moving forward.
python -m alembic upgrade head
uvicorn app.main:app --reload
```

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
cp .env.example .env
docker compose up -d
docker compose ps   # Confirm db is healthy before moving forward.
python -m alembic upgrade head
uvicorn app.main:app --reload
```

Then open:

- http://127.0.0.1:8000/health — health check
- http://127.0.0.1:8000/docs — interactive API docs (Swagger UI)

## Database

Postgres runs in Docker Compose, reading settings from `.env`.

### Start the database

```powershell
docker compose up -d
docker compose ps     # Show containers and their status. Confirm db shows healthy before running the app or tests.
```

### View the logs

```powershell
docker compose logs db
```

### Stop the database

```powershell
docker compose down   # Stops the container; data is kept.
```

> **WARNING:** Running `docker compose down -v` deletes the database volume. Use only when you want to start with an empty database.

### Enter SQL prompt

```powershell
docker compose exec db psql -U <user> -d <db>
```

> **NOTE**: Database must be running. Replace `<user>` with `POSTGRES_USER` and `<db>` with `POSTGRES_DB` in `.env` (see `.env.example`).

## Tests and linting

```powershell
alembic upgrade head          # Migrate database if necessary.
pytest                        # Database needs to be running.
pytest -m "not integration"   # Database does not need to be running.
ruff check .
```

## Roadmap

- [x] FastAPI skeleton, config, health check, first tests
- [x] PostgreSQL via Docker Compose
- [ ] GitHub Actions CI (lint + tests on every PR)
- [ ] Data model, migrations, user auth
- [ ] Upload flow: presigned URL to S3
- [ ] Job queue + analysis worker
- [ ] React + TypeScript front end with visualizer
- [ ] AWS deployment

## Design decisions

Recorded as the project grows, so the reasoning behind each choice is easy to find.

- **App factory (`create_app`)** — tests build a fresh app instance instead of sharing global state.
- **Unversioned `/health`, versioned `/api/v1`** — infrastructure checks stay stable while the public API can evolve.
- **Settings from environment variables** — the same code runs locally, in CI, and on AWS; secrets never live in the repo.
- **Database in Docker Compose** — the app and tests run against real Postgres and every machine uses the same version.
- **Pytest assumes migrations performed first** — tests don't migrate the development database, leaving that responsibility with the user.
