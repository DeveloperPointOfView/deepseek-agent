## Deepseek Agent — Copilot instructions

Purpose: give an AI coding agent the concrete, discoverable knowledge needed to be productive in this repo.

- Project entry points
  - FastAPI app: `backend/app/main.py` (create_app, startup verification, CORS, routers)
  - Routes live in `backend/app/routes/` (`chat.py`, `embeddings.py`). New endpoints should be added here and included in `main.py` with `app.include_router(...)` using the `/api/v1` prefix.

- Core libraries and patterns to reuse
  - Deepseek client wrapper: `backend/app/core/deepseek.py` — uses `httpx.AsyncClient`. Instances are created per request in the current code and must be closed via `await deepseek.close()` (see existing callers in `routes/*`). When editing or refactoring, preserve or explicitly manage the AsyncClient lifecycle.
  - Configuration: `backend/app/core/config.py` — a Pydantic `Settings` class with `get_settings()` (cached via `lru_cache`). Read config by calling `get_settings()` (not by parsing `.env` directly).
  - Logging: `backend/app/core/logger.py` — uses `logging.config.dictConfig` and writes to `app.log` and stdout. Keep this initializer (`setup_logging()`) near app startup to ensure consistent formatting.

- Important flows to understand
  - Startup: `main.create_app` calls `deepseek.verify_connection()` in the `@app.on_event('startup')` handler. This performs a `GET /models` to verify the API key/endpoint. Breaking that flow may cause the app to fail to start under production checks.
  - Request handling: `routes/*` create a `DeepseekAPI` with `get_settings().DEEPSEEK_API_KEY`, call the async method (`chat_completion` or `create_embedding`), then `await deepseek.close()`; exceptions are translated to HTTP 500 with the exception string.

- Developer workflows & commands (verified from repo)
  - Local dev (virtualenv):
    - python -m venv venv && source venv/bin/activate
    - cd backend && pip install -r requirements.txt
    - uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
  - Docker-compose (recommended for full stack):
    - docker compose up -d
    - docker compose logs -f
    - docker compose up -d --no-deps --build backend
  - Environment: copy `.env.example` -> `.env` and set `DEEPSEEK_API_KEY`. The `Settings` class reads `.env`.

- Conventions specific to this project
  - Router prefix convention: all public endpoints are mounted under `/api/v1` in `main.py`.
  - No central dependency injection for Deepseek client — each route currently creates/closes its own client. If you centralize the client (e.g. single app-scoped AsyncClient), update `startup`/`shutdown` to manage lifecycle and remove per-request `close()` calls.
  - Minimal error handling: endpoints wrap calls in try/except and raise `HTTPException(status_code=500, detail=str(e))`. Expect 500-wrapping of downstream errors unless changed.
  - Use `get_settings()` when you need config values; don't instantiate `Settings()` directly to avoid skipping the lru_cache behavior.

- Integration points / external dependencies
  - Deepseek API: base URL default `https://api.deepseek.com/v1` (configurable by `DEEPSEEK_API_BASE`). Client uses `Authorization: Bearer <key>` header.
  - Optional Redis and MongoDB: `REDIS_URL` and `MONGODB_URL` exist in config but are not enforced by code paths in the current repo—check for future uses before adding infra-dependent features.
  - Docker and `wait-for-it.sh` are present: tests and CI may expect service readiness scripts.

- Small code examples (copy/paste safe)
  - Calling chat endpoint (already in README):
    - POST /api/v1/chat/completions with JSON body {"messages": [{"role":"user","content":"..."}], "temperature":0.7 }

- When editing/adding features, watch for these pitfalls
  - Do not leak AsyncClient instances — always call `await client.aclose()` or use an app-scoped client and close it on shutdown.
  - If you change model names or endpoints, update `DEEPSEEK_MODEL` default in `config.py` and any route defaults.
  - Logging goes to `app.log` in repo root; CI or containers may need adjustments to capture logs.

- Quick code hunting pointers (where to look for related logic)
  - API wiring & CORS: `backend/app/main.py`
  - Deepseek wrapper & HTTP calls: `backend/app/core/deepseek.py`
  - Config & env: `backend/app/core/config.py`
  - Logging: `backend/app/core/logger.py`
  - Routes: `backend/app/routes/*.py`
  - Docker: `Dockerfile`, `docker-compose.yml`, `wait-for-it.sh`

If any of the above areas are ambiguous or you want me to include CI/PR checklist items (tests, linting steps) that are not present in the repo, tell me which you'd like and I will iterate. 
