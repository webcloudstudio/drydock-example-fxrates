"""The per-request database dependency: opened per request, closed after, nothing cached."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.dependencies import DatabaseDep, get_database
from persistence import Database, initialize_database


def _probe_app() -> FastAPI:
    app = FastAPI()

    @app.get("/count")
    def count(db: DatabaseDep) -> dict:
        return {"count": len(db.rates.list_all())}

    return app


def test_get_database_yields_an_open_store(database_env: Callable[..., None], tmp_path: Path) -> None:
    database_env(path=str(tmp_path / "app.db"))
    initialize_database(str(tmp_path / "app.db")).close()

    generator = get_database()
    database = next(generator)
    try:
        assert isinstance(database, Database)
        assert database.rates.list_all() == []
    finally:
        generator.close()


def test_request_reads_the_store_configured_at_call_time(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    store = tmp_path / "first.db"
    database_env(path=str(store))
    initialize_database(str(store)).close()

    client = TestClient(_probe_app())
    assert client.get("/count").json() == {"count": 0}


def test_later_load_is_visible_to_the_next_request(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    store = str(tmp_path / "app.db")
    database_env(path=store)
    initialize_database(store).close()
    client = TestClient(_probe_app())
    assert client.get("/count").json() == {"count": 0}

    writer = initialize_database(store)
    try:
        writer.rates.replace_rate(date="2025-01-02", currency="USD", rate="1.0345")
    finally:
        writer.close()

    assert client.get("/count").json() == {"count": 1}


def test_dependency_can_be_replaced_with_an_override(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    app = _probe_app()
    store = str(tmp_path / "unused.db")
    database_env(path=store)
    initialize_database(store).close()
    sentinel: list[object] = []

    def override():
        sentinel.append(True)
        yield from get_database()

    app.dependency_overrides[get_database] = override

    assert TestClient(app).get("/count").json() == {"count": 0}
    assert sentinel == [True]
