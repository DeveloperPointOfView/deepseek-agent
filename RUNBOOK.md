# Runbook — Deepseek Agent

This runbook documents how to run the Deepseek Agent locally and with Docker Compose. Use it for development, smoke tests, and quick troubleshooting.

Prerequisites
- Docker & Docker Compose (for full-stack runs)
- Python 3.10+ (for local venv runs)
- A valid Deepseek API key

1) Prepare environment
- Copy the example env and set secrets:
  - cp .env.example .env
  - Edit `.env` and set `DEEPSEEK_API_KEY` (and optionally `DEEPSEEK_MODEL`, `DEEPSEEK_API_BASE`, `REDIS_URL`, `MONGODB_URL`).

2) Run with Docker Compose (recommended)

- Start services in background:
  ```zsh
  docker compose up -d
  ```

- Follow logs (live):
  ```zsh
  docker compose logs -f
  ```

- Rebuild backend only after changes:
  ```zsh
  docker compose up -d --no-deps --build backend
  ```

- Smoke test once up:
  ```zsh
  curl http://localhost:8000/health
  # expect: {"status":"healthy","service":"deepseek-agent"}
  ```

3) Local development (venv)

- Create & activate venv (zsh):
  ```zsh
  python3 -m venv .venv
  source .venv/bin/activate
  ```

- Install dependencies and run:
  ```zsh
  cd backend
  pip install -r requirements.txt
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
  ```

- Open API docs:
  - http://localhost:8000/docs
  - http://localhost:8000/redoc

4) Quick validation commands
- Syntax check:
  ```zsh
  python3 -m py_compile backend/app/main.py backend/app/core/dependencies.py backend/app/routes/chat.py backend/app/routes/embeddings.py
  ```

- Health endpoint:
  ```zsh
  curl http://localhost:8000/health
  ```

- Chat example:
  ```zsh
  curl -X POST http://localhost:8000/api/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{"messages":[{"role":"user","content":"Hello"}],"temperature":0.7}'
  ```

5) Logs & troubleshooting
- App log file: `app.log` in repo root (configured by `backend/app/core/logger.py`).
- If startup fails, check:
  - `docker compose logs backend` (docker)
  - `tail -f app.log` (local)
  - Confirm `DEEPSEEK_API_KEY` is set — startup verifies Deepseek connection using `/models` and may fail if key or endpoint is invalid.

6) Project-specific notes
- Entry point: `backend/app/main.py` — creates app-scoped `DeepseekAPI` on startup and closes it on shutdown. The client is available via `app.state.deepseek`.
- Dependency helper: `backend/app/core/dependencies.py` exposes `get_deepseek` for routes to `Depends(...)` on.
- Routes: `backend/app/routes/chat.py` and `backend/app/routes/embeddings.py` use `get_deepseek` and are mounted under `/api/v1`.
- Config: `backend/app/core/config.py` — use `get_settings()` (cached) rather than instantiating `Settings()`.

7) CI / PR suggestions (optional)
- Add a lightweight GitHub Action that:
  - installs python 3.11
  - pip install -r backend/requirements.txt
  - runs `python -m py_compile` on changed files
  - optionally starts uvicorn and curls `/health` to ensure the app boots

If you want, I can add a minimal GitHub Actions workflow or run a local smoke test now. Tell me which you prefer.
