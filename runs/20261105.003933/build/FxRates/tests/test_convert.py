"""GET /convert: exact decimal conversion, half-to-even rounding, and the 404/422 contract.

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
    database_env(path=str(tmp_path / "convert.db"))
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


def test_convert_gives_the_rate_and_result_from_the_stored_rates(db: Database, client: TestClient) -> None:
    _seed(db, "2994-01-09", {"ZZA": "1.0393", "ZZB": "160.99"})

    response = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "100.5", "date": "2994-01-10"})

    assert response.status_code == 200
    rate, result = _expected("100.5", "1.0393", "160.99")
    assert response.json() == {
        "date": "2994-01-09",
        "from": "ZZA",
        "to": "ZZB",
        "amount": "100.5",
        "rate": rate,
        "result": result,
    }


def test_convert_without_a_date_uses_the_latest_publication(db: Database, client: TestClient) -> None:
    _seed(db, "2994-01-20", {"ZZA": "2", "ZZB": "4"})
    _seed(db, "2994-01-21", {"ZZA": "2", "ZZB": "8"})

    body = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "1"}).json()

    assert body["date"] == "2994-01-21"
    assert body["rate"] == "4.000000"
    assert body["result"] == "4.00"


def test_convert_result_rounds_half_to_even_at_two_decimals(db: Database, client: TestClient) -> None:
    _seed(db, "2994-02-09", {"ZZA": "1", "ZZB": "1"})

    down = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "0.125", "date": "2994-02-09"}).json()
    up = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "0.135", "date": "2994-02-09"}).json()

    assert down["result"] == "0.12"
    assert up["result"] == "0.14"


def test_convert_rate_rounds_half_to_even_at_six_decimals(db: Database, client: TestClient) -> None:
    # 1 / 8 = 0.125 exactly; rounding at six decimals leaves 0.125000, so use a tie at the sixth place.
    _seed(db, "2994-02-10", {"ZZA": "1", "ZZB": "1.0000015"})

    body = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "1", "date": "2994-02-10"}).json()

    assert body["rate"] == "1.000002"


def test_convert_eur_base_uses_an_implicit_rate_of_one(db: Database, client: TestClient) -> None:
    _seed(db, "2994-03-09", {"ZZB": "161.77"})

    out = client.get(ROUTE, params={"from": "EUR", "to": "ZZB", "amount": "250.25", "date": "2994-03-09"}).json()
    back = client.get(ROUTE, params={"from": "ZZB", "to": "EUR", "amount": "250.25", "date": "2994-03-09"}).json()

    rate, result = _expected("250.25", "1", "161.77")
    assert out["rate"] == rate
    assert out["result"] == result
    back_rate, back_result = _expected("250.25", "161.77", "1")
    assert back["rate"] == back_rate
    assert back["result"] == back_result


def test_convert_same_currency_gives_rate_one_and_the_amount(db: Database, client: TestClient) -> None:
    _seed(db, "2994-04-09", {"ZZA": "3.3333"})

    for code in ["ZZA", "EUR"]:
        body = client.get(ROUTE, params={"from": code, "to": code, "amount": "12.345", "date": "2994-04-09"}).json()
        assert body["rate"] == "1.000000"
        assert body["result"] == "12.34"
        assert body["amount"] == "12.345"


def test_convert_zero_amount_gives_zero_result_with_the_same_rate(db: Database, client: TestClient) -> None:
    _seed(db, "2994-05-09", {"ZZA": "1.0393", "ZZB": "160.99"})
    base = {"from": "ZZA", "to": "ZZB", "date": "2994-05-09"}

    nonzero = client.get(ROUTE, params={**base, "amount": "5"}).json()
    zero = client.get(ROUTE, params={**base, "amount": "0"}).json()

    assert zero["rate"] == nonzero["rate"]
    assert zero["result"] == "0.00"
    assert zero["amount"] == "0"


def test_convert_echoes_the_amount_exactly_as_given(db: Database, client: TestClient) -> None:
    _seed(db, "2994-06-09", {"ZZA": "2", "ZZB": "4"})

    body = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "007.50", "date": "2994-06-09"}).json()

    assert body["amount"] == "007.50"
    assert body["result"] == "15.00"


def test_convert_unknown_target_currency_answers_404(db: Database, client: TestClient) -> None:
    _seed(db, "2994-07-09", {"ZZA": "2"})

    response = client.get(ROUTE, params={"from": "ZZA", "to": "ZZQ", "amount": "1", "date": "2994-07-09"})

    assert response.status_code == 404


def test_convert_unknown_source_currency_answers_404(db: Database, client: TestClient) -> None:
    _seed(db, "2994-07-10", {"ZZA": "2"})

    response = client.get(ROUTE, params={"from": "ZZQ", "to": "ZZA", "amount": "1", "date": "2994-07-10"})

    assert response.status_code == 404


def test_convert_date_before_every_publication_answers_404(db: Database, client: TestClient) -> None:
    _seed(db, "2994-08-09", {"ZZA": "2"})

    response = client.get(ROUTE, params={"from": "ZZA", "to": "EUR", "amount": "1", "date": "1900-01-01"})

    assert response.status_code == 404


def test_convert_on_an_empty_store_answers_404(client: TestClient) -> None:
    response = client.get(ROUTE, params={"from": "EUR", "to": "EUR", "amount": "1"})

    assert response.status_code == 404


@pytest.mark.parametrize("missing", ["from", "to", "amount"])
def test_convert_missing_required_parameter_answers_422(db: Database, client: TestClient, missing: str) -> None:
    _seed(db, "2994-09-09", {"ZZA": "2", "ZZB": "4"})
    params = {"from": "ZZA", "to": "ZZB", "amount": "1", "date": "2994-09-09"}
    del params[missing]

    assert client.get(ROUTE, params=params).status_code == 422


@pytest.mark.parametrize("bad_amount", ["abc", "1e5", "-5", "1.", ".5", ""])
def test_convert_malformed_amount_answers_422(db: Database, client: TestClient, bad_amount: str) -> None:
    _seed(db, "2994-10-09", {"ZZA": "2", "ZZB": "4"})

    response = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": bad_amount, "date": "2994-10-09"})

    assert response.status_code == 422


@pytest.mark.parametrize("bad_date", ["2025-13-01", "2025-02-30", "nope"])
def test_convert_malformed_date_answers_422(db: Database, client: TestClient, bad_date: str) -> None:
    _seed(db, "2994-11-09", {"ZZA": "2", "ZZB": "4"})

    response = client.get(ROUTE, params={"from": "ZZA", "to": "ZZB", "amount": "1", "date": bad_date})

    assert response.status_code == 422
