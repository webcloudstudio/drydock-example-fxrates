<!-- Compacted from ARCHITECTURE.md sha256=45bebd75157fd8b63549cee0b147eefb03202f171fce73a52672d97de0d3803f on 2026-11-04 by drydock build agent -->

Project: fxrates (Python 3.11+, uv, FastAPI/uvicorn, SQLite via generated `persistence` package).
Config boundary: `fxrates_app.config.database_dsn() -> str`. Order: env `DATABASE_URL` (returned unchanged, incl. `sqlite://` prefix), then `DATABASE_PATH` (returned unchanged), then `data/app.db`. Unset or empty = skipped. Read at call time. Return value goes to `persistence.open_database(dsn)`.
Constants: `DATABASE_URL_ENV`, `DATABASE_PATH_ENV`, `DEFAULT_DATABASE_PATH` in `fxrates_app.config`.
Test runner: `sh bin/test.sh` runs `python -m pytest -q` in `.venv`; exit 0 on pass, non-zero on failure; log in `data/logs/`.
Pytest: `testpaths=["tests"]`, `pythonpath=["."]`. Fixture `database_env` in `tests/conftest.py`.
Dependencies: runtime `fastapi`, `uvicorn`; dev group `pytest`, `httpx2`. Lock: `uv.lock`.
Env template: `.env.example` documents DATABASE_URL and DATABASE_PATH.
