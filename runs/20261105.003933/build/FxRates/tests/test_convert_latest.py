"""GET /convert without a ``date``: the latest publication is the effective date.

Each test uses its own store under ``tmp_path``. Expected values are computed here with ``decimal``
at high precision and rounded only at the output, then compared with the parsed JSON body.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from decimal import ROUND_HALF_EVEN, Decimal, localcontext
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app_server.testing import web_client
from fxrates_app.config import database_dsn
from persistence import Database, initialize_database

ROUTE = "/convert"


@pytest.fixture
def db(database_env: Callable[..., None], tmp_path: Path) -> Iterator[Database]:
    database_env(path=str(tmp_path / "convert_latest.db"))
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


def _expected(amount: str, from_rate: str, to_rate: str) -> tuple[str, str]:
    with localcontext() as ctx:
        ctx.prec = 60
        rate = (Decimal(to_rate) / Decimal(from_rate)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
        result = (Decimal(amount) * Decimal(to_rate) / Decimal(from_rate)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_EVEN
        )
    return f"{rate:.6f}", f"{result:.2f}"


def test_convert_without_a_date_reports_the_latest_stored_date(db: Database, client: TestClient) -> None:
    _seed(db, "2999-12-30", {"ZZA": "5", "ZZB": "11"})
    _seed(db, "2999-12-31", {"ZZA": "3", "ZZB": "7"})

    response = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "10.05"})

    assert response.status_code == 200
    body = response.json()
    rate, result = _expected("10.05", "3", "7")
    assert body == {
        "date": "2999-12-31",
        "from": "ZZA",
        "to": "ZZB",
        "amount": "10.05",
        "rate": rate,
        "result": result,
    }


def test_convert_without_a_date_takes_the_rate_from_the_latest_date_only(db: Database, client: TestClient) -> None:
    _seed(db, "2999-11-01", {"ZZA": "5", "ZZB": "11"})
    _seed(db, "2999-11-02", {"ZZA": "3", "ZZB": "7"})

    body = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "1"}).json()

    assert body["date"] == "2999-11-02"
    assert body["rate"] == f"{Decimal('7') / Decimal('3'):.6f}"


def test_convert_from_eur_without_a_date_uses_an_implicit_rate_of_one(db: Database, client: TestClient) -> None:
    _seed(db, "2999-12-31", {"ZZB": "7.3"})

    response = client.get(ROUTE, params={"from": "EUR", "to": "ZZB", "amount": "100"})

    assert response.status_code == 200
    body = response.json()
    rate, result = _expected("100", "1", "7.3")
    assert body["date"] == "2999-12-31"
    assert body["rate"] == rate
    assert body["result"] == result


def test_convert_without_a_date_answers_404_when_a_currency_lacks_a_rate_on_the_latest_date(
    db: Database, client: TestClient
) -> None:
    _seed(db, "2999-10-01", {"ZZA": "2", "ZZB": "4"})
    _seed(db, "2999-10-02", {"ZZA": "2"})

    response = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "1"})

    assert response.status_code == 404


def test_convert_without_a_date_sees_a_publication_stored_after_an_earlier_request(
    db: Database, client: TestClient
) -> None:
    _seed(db, "2999-09-01", {"ZZA": "2", "ZZB": "4"})
    first = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "1"}).json()

    _seed(db, "2999-09-02", {"ZZA": "2", "ZZB": "8"})
    second = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "1"}).json()

    assert first["date"] == "2999-09-01"
    assert second["date"] == "2999-09-02"
    assert second["rate"] == "4.000000"


@pytest.mark.parametrize("params", [
    {"from": "USD", "to": "GBP"},
    {"from": "USD", "to": "GBP", "amount": "abc"},
])
def test_convert_without_a_date_still_validates_the_amount(db: Database, client: TestClient, params: dict[str, str]) -> None:
    _seed(db, "2999-08-31", {"USD": "1.1", "GBP": "0.9"})

    assert client.get(ROUTE, params=params).status_code == 422
