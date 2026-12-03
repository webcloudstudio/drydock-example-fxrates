"""HTTP routes: GET /health, /currencies, /stats, and /history/{code}.

Each test uses its own store under ``tmp_path``. Rates are seeded through the repository and the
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
    database_env(path=str(tmp_path / "routes.db"))
    database = initialize_database(database_dsn())
    try:
        yield database
    finally:
        database.close()


@pytest.fixture
def client(db: Database) -> TestClient:
    return web_client()


def _seed(db: Database, currency: str, points: list[tuple[str, str]]) -> None:
    for day, rate in points:
        db.rates.replace_rate(date=day, currency=currency, rate=rate)


# --- GET /health -----------------------------------------------------------------------------


def test_health_answers_ok_with_only_the_status_key(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_answers_without_opening_the_store(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    missing = tmp_path / "missing" / "app.db"
    database_env(path=str(missing))

    response = web_client().get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert not missing.parent.exists()


# --- GET /currencies -------------------------------------------------------------------------


def test_currencies_lists_each_stored_currency_once_in_ascending_order(
    db: Database, client: TestClient
) -> None:
    _seed(db, "ZZB", [("2999-07-01", "2.5")])
    _seed(db, "ZZA", [("2999-07-01", "1.5"), ("2999-07-02", "1.6")])

    response = client.get("/currencies")

    assert response.status_code == 200
    assert response.json() == {"base": "EUR", "currencies": ["ZZA", "ZZB"]}


def test_currencies_on_an_empty_store_is_an_empty_list_with_base_eur(client: TestClient) -> None:
    response = client.get("/currencies")

    assert response.status_code == 200
    assert response.json() == {"base": "EUR", "currencies": []}


def test_currencies_omits_eur_unless_it_has_a_stored_rate(db: Database, client: TestClient) -> None:
    _seed(db, "USD", [("2999-07-01", "1.1")])

    assert client.get("/currencies").json()["currencies"] == ["USD"]


# --- GET /stats ------------------------------------------------------------------------------


def test_stats_on_an_empty_store_reports_zero_counts_and_null_bounds(client: TestClient) -> None:
    response = client.get("/stats")

    assert response.status_code == 200
    assert response.json() == {"dates": 0, "rates": 0, "first": None, "last": None}


def test_stats_counts_rows_and_distinct_dates_with_bounds(db: Database, client: TestClient) -> None:
    _seed(db, "ZZA", [("2999-09-01", "1.5"), ("2999-09-02", "1.75")])
    _seed(db, "ZZB", [("2999-09-01", "2.5")])

    response = client.get("/stats")

    assert response.status_code == 200
    assert response.json() == {"dates": 2, "rates": 3, "first": "2999-09-01", "last": "2999-09-02"}


def test_stats_reflects_a_rate_stored_after_an_earlier_request(db: Database, client: TestClient) -> None:
    assert client.get("/stats").json()["rates"] == 0

    _seed(db, "ZZA", [("2999-09-03", "1.5")])

    assert client.get("/stats").json() == {"dates": 1, "rates": 1, "first": "2999-09-03", "last": "2999-09-03"}


# --- GET /history/{code} ---------------------------------------------------------------------


def test_history_lists_points_ascending_with_min_max_by_value_as_stored_text(
    db: Database, client: TestClient
) -> None:
    seeded = [("2999-03-01", "9.5"), ("2999-03-02", "1.2"), ("2999-03-03", "1.10"), ("2999-03-05", "10.25")]
    _seed(db, "ZZH", seeded)

    response = client.get("/history/ZZH")

    assert response.status_code == 200
    body = response.json()
    assert body["currency"] == "ZZH"
    assert body["base"] == "EUR"
    assert body["count"] == 4
    assert body["min"] == "1.10"
    assert body["max"] == "10.25"
    assert body["points"] == [{"date": d, "rate": r} for d, r in seeded]


def test_history_mean_is_exact_and_written_with_six_decimals(db: Database, client: TestClient) -> None:
    _seed(db, "ZZK", [("2999-06-01", "1.5"), ("2999-06-02", "2.25")])

    body = client.get("/history/ZZK").json()

    assert body["mean"] == "1.875000"


def test_history_mean_rounds_a_tie_half_to_even_upward(db: Database, client: TestClient) -> None:
    # (1.000001 + 1.000002) / 2 = 1.0000015; the sixth decimal 1 is odd, so the tie rounds to 2.
    _seed(db, "ZZJ", [("2999-05-01", "1.000001"), ("2999-05-02", "1.000002")])

    assert client.get("/history/ZZJ").json()["mean"] == "1.000002"


def test_history_mean_rounds_a_tie_half_to_even_downward(db: Database, client: TestClient) -> None:
    # (1.000000 + 1.000001) / 2 = 1.0000005; the sixth decimal 0 is even, so the tie rounds to 0.
    _seed(db, "ZZL", [("2999-05-03", "1.000000"), ("2999-05-04", "1.000001")])

    assert client.get("/history/ZZL").json()["mean"] == "1.000000"


def test_history_start_and_end_are_inclusive_and_each_can_be_given_alone(
    db: Database, client: TestClient
) -> None:
    seeded = [("2999-04-01", "2.1"), ("2999-04-02", "2.2"), ("2999-04-03", "2.3"), ("2999-04-04", "2.4")]
    _seed(db, "ZZI", seeded)

    both = client.get("/history/ZZI", params={"start": "2999-04-02", "end": "2999-04-03"}).json()
    from_start = client.get("/history/ZZI", params={"start": "2999-04-02"}).json()
    to_end = client.get("/history/ZZI", params={"end": "2999-04-03"}).json()

    assert [p["date"] for p in both["points"]] == ["2999-04-02", "2999-04-03"]
    assert both["count"] == 2
    assert [p["date"] for p in from_start["points"]] == ["2999-04-02", "2999-04-03", "2999-04-04"]
    assert [p["date"] for p in to_end["points"]] == ["2999-04-01", "2999-04-02", "2999-04-03"]


def test_history_of_a_currency_with_no_stored_rate_is_404(client: TestClient) -> None:
    assert client.get("/history/QQQ").status_code == 404


def test_history_of_a_currency_with_no_stored_rate_is_404_even_with_bounds(client: TestClient) -> None:
    response = client.get("/history/QQQ", params={"start": "2999-01-01", "end": "2999-12-31"})

    assert response.status_code == 404


def test_history_of_eur_is_404_because_eur_has_no_stored_rows(db: Database, client: TestClient) -> None:
    _seed(db, "USD", [("2999-07-01", "1.1")])

    assert client.get("/history/EUR").status_code == 404


def test_history_of_a_known_currency_outside_the_period_is_200_with_empty_summary(
    db: Database, client: TestClient
) -> None:
    _seed(db, "ZZN", [("2999-02-01", "3.5")])

    response = client.get("/history/ZZN", params={"start": "2999-12-01"})

    assert response.status_code == 200
    assert response.json()["count"] == 0
    assert response.json()["points"] == []


def test_history_with_start_after_end_is_200_with_empty_summary(db: Database, client: TestClient) -> None:
    _seed(db, "ZZO", [("2999-07-12", "6.5"), ("2999-07-15", "6.6")])

    response = client.get("/history/ZZO", params={"start": "2999-07-20", "end": "2999-07-10"})

    assert response.status_code == 200
    assert response.json() == {
        "currency": "ZZO",
        "base": "EUR",
        "count": 0,
        "min": None,
        "max": None,
        "mean": None,
        "points": [],
    }


# --- GET /rates/{date} -----------------------------------------------------------------------


def test_rates_on_a_published_date_returns_every_stored_rate_as_exact_text(
    db: Database, client: TestClient
) -> None:
    stored = {"ZZA": "0.943", "ZZB": "161.5", "ZZC": "1.0393"}
    for code, text in stored.items():
        db.rates.replace_rate(date="2997-03-14", currency=code, rate=text)

    response = client.get("/rates/2997-03-14")

    assert response.status_code == 200
    assert response.json() == {
        "date": "2997-03-14",
        "requested": "2997-03-14",
        "base": "EUR",
        "rates": stored,
    }


def test_rates_on_a_non_publication_date_answers_with_the_latest_earlier_publication(
    db: Database, client: TestClient
) -> None:
    _seed_rate(db, "2997-03-10", "ZZA", "1.1")
    _seed_rate(db, "2997-03-14", "ZZA", "1.2")
    _seed_rate(db, "2997-03-14", "ZZB", "2.2")

    response = client.get("/rates/2997-03-16")

    assert response.status_code == 200
    assert response.json() == {
        "date": "2997-03-14",
        "requested": "2997-03-16",
        "base": "EUR",
        "rates": {"ZZA": "1.2", "ZZB": "2.2"},
    }


def test_rates_before_every_publication_is_404(db: Database, client: TestClient) -> None:
    _seed_rate(db, "2997-03-14", "ZZA", "1.1")

    assert client.get("/rates/1900-01-01").status_code == 404


def test_rates_on_an_empty_store_is_404(client: TestClient) -> None:
    assert client.get("/rates/2997-03-14").status_code == 404


@pytest.mark.parametrize("bad", ["2025-13-01", "2025-02-30", "not-a-date", "2025-1-5"])
def test_rates_malformed_or_impossible_date_is_422(db: Database, client: TestClient, bad: str) -> None:
    _seed_rate(db, "2997-03-14", "ZZA", "1.1")

    assert client.get(f"/rates/{bad}").status_code == 422


def test_rates_sees_a_rate_stored_after_an_earlier_request(db: Database, client: TestClient) -> None:
    _seed_rate(db, "2997-04-02", "ZZA", "1.5")
    assert client.get("/rates/2997-04-02").json()["rates"] == {"ZZA": "1.5"}

    _seed_rate(db, "2997-04-02", "ZZB", "2.5")

    assert client.get("/rates/2997-04-02").json()["rates"] == {"ZZA": "1.5", "ZZB": "2.5"}


def _seed_rate(db: Database, day: str, currency: str, rate: str) -> None:
    db.rates.replace_rate(date=day, currency=currency, rate=rate)


@pytest.mark.parametrize(
    "params",
    [{"start": "2025-01-31-x"}, {"end": "not-a-date"}, {"start": "2025-02-30"}],
)
def test_history_malformed_or_impossible_bounds_are_rejected_with_422(
    client: TestClient, params: dict[str, str]
) -> None:
    assert client.get("/history/USD", params=params).status_code == 422
