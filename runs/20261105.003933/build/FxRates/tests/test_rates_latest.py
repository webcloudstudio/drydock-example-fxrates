"""GET /rates/latest: the newest publication, 404 on an empty store, and no caching between requests.

Each test uses its own store under ``tmp_path``; rates are seeded through the repository and the
responses are read back as parsed JSON with their status codes.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app_server.testing import web_client
from fxrates_app.config import database_dsn
from persistence import Database, initialize_database


@pytest.fixture
def db(database_env: Callable[..., None], tmp_path: Path) -> Iterator[Database]:
    database_env(path=str(tmp_path / "latest.db"))
    database = initialize_database(database_dsn())
    try:
        yield database
    finally:
        database.close()


@pytest.fixture
def client(db: Database) -> TestClient:
    return web_client()


def _seed(db: Database, day: str, rates: dict[str, str]) -> None:
    for code, text in rates.items():
        db.rates.replace_rate(date=day, currency=code, rate=text)


def test_latest_returns_the_newest_publication_with_requested_latest(db: Database, client: TestClient) -> None:
    _seed(db, "2999-01-04", {"ZZA": "1.1"})
    _seed(db, "2999-01-05", {"ZZA": "1.2", "ZZB": "9.75"})

    response = client.get("/rates/latest")

    assert response.status_code == 200
    assert response.json() == {
        "date": "2999-01-05",
        "requested": "latest",
        "base": "EUR",
        "rates": {"ZZA": "1.2", "ZZB": "9.75"},
    }


def test_latest_returns_rates_as_stored_text_not_floats(db: Database, client: TestClient) -> None:
    _seed(db, "2999-01-06", {"ZZA": "1.10", "ZZB": "2.0000"})

    rates = client.get("/rates/latest").json()["rates"]

    assert rates == {"ZZA": "1.10", "ZZB": "2.0000"}


def test_latest_on_an_empty_store_answers_404(client: TestClient) -> None:
    response = client.get("/rates/latest")

    assert response.status_code == 404


def test_latest_is_not_treated_as_a_date_so_it_never_answers_422(db: Database, client: TestClient) -> None:
    _seed(db, "2999-01-07", {"ZZA": "1.1"})

    response = client.get("/rates/latest")

    assert response.status_code != 422
    assert response.status_code == 200


def test_latest_sees_a_publication_stored_after_an_earlier_request(db: Database, client: TestClient) -> None:
    _seed(db, "2999-01-08", {"ZZA": "1.1"})
    assert client.get("/rates/latest").json()["date"] == "2999-01-08"

    _seed(db, "2999-01-09", {"ZZA": "1.2"})

    assert client.get("/rates/latest").json()["date"] == "2999-01-09"


def test_a_dated_request_still_resolves_through_the_date_route(db: Database, client: TestClient) -> None:
    _seed(db, "2999-01-10", {"ZZA": "1.1"})
    _seed(db, "2999-01-11", {"ZZA": "1.2"})

    response = client.get("/rates/2999-01-10")

    assert response.status_code == 200
    assert response.json()["date"] == "2999-01-10"
    assert response.json()["requested"] == "2999-01-10"
