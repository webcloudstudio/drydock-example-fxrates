"""Load visibility: a load committed through the CLI is seen by the next HTTP request.

The client is created once and reused across loads, so the test proves that nothing is cached
between requests. Each test uses its own store under ``tmp_path``.
"""

from __future__ import annotations

import csv
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app_server.testing import web_client
from cli.testing import cli_runner
from fxrates_app.config import database_dsn
from persistence import Database, initialize_database


@pytest.fixture
def db(database_env: Callable[..., None], tmp_path: Path) -> Iterator[Database]:
    database_env(path=str(tmp_path / "visibility.db"))
    database = initialize_database(database_dsn())
    try:
        yield database
    finally:
        database.close()


def _write_ecb(path: Path, codes: list[str], rows: list[tuple[str, list[str]]]) -> Path:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["Date", *codes, ""])
        for day, values in rows:
            writer.writerow([day, *values, ""])
    return path


def test_stats_increase_by_exactly_the_loaded_dates_and_rates(db: Database, tmp_path: Path) -> None:
    codes = ["ZZX", "ZZY"]
    rows = [("2998-05-02", ["1.25", "2.5"]), ("2998-05-01", ["1.5", "N/A"])]
    stored = sum(1 for _, values in rows for value in values if value != "N/A")
    path = _write_ecb(tmp_path / "visibility.csv", codes, rows)
    client: TestClient = web_client()
    before = client.get("/stats").json()

    code, _, _ = cli_runner("load", str(path))

    assert code == 0
    after = client.get("/stats").json()
    assert after["dates"] == before["dates"] + len(rows)
    assert after["rates"] == before["rates"] + stored
    assert after["last"] >= max(day for day, _ in rows)


def test_reloading_the_same_file_leaves_the_reported_stats_unchanged(db: Database, tmp_path: Path) -> None:
    path = _write_ecb(tmp_path / "again.csv", ["ZZX"], [("2998-06-01", ["1.5"]), ("2998-06-02", ["1.6"])])
    client = web_client()
    assert cli_runner("load", str(path))[0] == 0
    after_first = client.get("/stats").json()

    assert cli_runner("load", str(path))[0] == 0

    assert client.get("/stats").json() == after_first


def test_a_currency_loaded_after_an_earlier_request_is_listed_by_the_next_request(
    db: Database, tmp_path: Path
) -> None:
    path = _write_ecb(tmp_path / "one.csv", ["ZZQ"], [("2998-04-01", ["3.125"])])
    client = web_client()
    assert "ZZQ" not in client.get("/currencies").json()["currencies"]

    assert cli_runner("load", str(path))[0] == 0

    assert "ZZQ" in client.get("/currencies").json()["currencies"]
