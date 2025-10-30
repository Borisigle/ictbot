# Binance Monorepo Starter

This repository bootstraps a two-service stack designed for rapid experimentation with Binance data and tooling. It contains a FastAPI backend and a Next.js frontend sharing common configuration through a single `.env` file.

```
.
├── backend/               # FastAPI application managed with Poetry
├── frontend/              # Next.js 14 application managed with npm
├── docker-compose.yml     # Local orchestration for both services
├── .env.example           # Template for shared environment variables
└── README.md              # You're here
```

## Prerequisites

- Python 3.11+
- [Poetry](https://python-poetry.org/docs/#installation)
- Node.js 20+ and npm 10+
- Docker and Docker Compose (optional, for containerized local development)

## Environment configuration

1. Copy the example environment file and populate it with your Binance credentials:
   ```bash
   cp .env.example .env
   ```
2. The same `.env` file is used by both services during development and via Docker Compose.

> **Security tip:** Never commit `.env` files with real credentials. `.env` is already ignored in `.gitignore`.

## Backend (FastAPI + Poetry)

```bash
cd backend
poetry install
poetry run uvicorn app.main:app --reload
```

The API will be available at <http://localhost:8000>. Useful endpoints include:

- `GET /` – root placeholder endpoint
- `GET /api/health` – backend health check
- `GET /api/binance-config` – quick visibility into configured Binance settings

### Tooling commands

Run all commands from `backend/`:

- Lint: `poetry run ruff check .`
- Format: `poetry run black .`
- Tests: `poetry run pytest`

## Frontend (Next.js + npm)

```bash
cd frontend
npm install
npm run dev
```

The web app will be available at <http://localhost:3000>. It includes:

- `/` – placeholder dashboard showing the configured Binance base URL
- `/api/health` – Next.js route returning a simple status payload

### Tooling commands

Run all commands from `frontend/`:

- Lint: `npm run lint`
- Format: `npm run format`
- Format check: `npm run format:check`
- Type-check: `npm run type-check`
- Tests: `npm run test`

## Docker Compose workflow

Bring up both services together with shared configuration:

```bash
docker compose up --build
```

- Backend: <http://localhost:8000>
- Frontend: <http://localhost:3000>

Changes made to the source code are reflected live thanks to bind mounts, so you can continue using your usual editors and tooling.

Stop the stack with `Ctrl+C`, or run `docker compose down` to remove containers.

## CI-ready scripts

Both applications expose linting, formatting, and testing commands suitable for wiring into CI pipelines. See the sections above for exact commands.

## Next steps

- Replace placeholder endpoints/pages with real features.
- Extend the shared configuration in `.env` as needed.
- Integrate additional quality gates (type-checking, end-to-end tests, etc.) when ready.
