"""``cross_rate``: exact ratios with EUR as the implicit base of 1, read from a per-test store."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from decimal import Decimal, localcontext
from pathlib import Path

import pytest

from fxrates_app.config import database_dsn
from fxrates_app.crossrate import RateNotFound, cross_rate
from persistence import Database, initialize_database


@pytest.fixture
def db(database_env: Callable[..., None], tmp_path: Path) -> Iterator[Database]:
    database_env(path=str(tmp_path / "crossrate.db"))
    database = initialize_database(database_dsn())
    try:
        yield database
    finally:
        database.close()


def _seed(db: Database, day: str, rates: dict[str, str]) -> None:
    for code, text in rates.items():
        db.rates.replace_rate(date=day, currency=code, rate=text)


def test_ratio_is_to_rate_divided_by_from_rate_from_stored_text(db: Database) -> None:
    _seed(db, "2995-02-09", {"ZZA": "3", "ZZB": "5.5"})

    result = cross_rate(db, "ZZA", "ZZB", "2995-02-10")

    assert result.date == "2995-02-09"
    assert result.from_rate == Decimal("3")
    assert result.to_rate == Decimal("5.5")
    assert isinstance(result.ratio, Decimal)
    with localcontext() as context:
        context.prec = 60
        expected = Decimal("5.5") / Decimal("3")
    assert result.ratio.quantize(Decimal("1e-12")) == expected.quantize(Decimal("1e-12"))


def test_ratio_is_not_rounded_and_keeps_more_than_six_places(db: Database) -> None:
    _seed(db, "2995-02-11", {"ZZA": "3", "ZZB": "1"})

    result = cross_rate(db, "ZZA", "ZZB", "2995-02-11")

    assert result.ratio > Decimal("0.333333")
    assert result.ratio < Decimal("0.3333334")


def test_eur_as_from_currency_has_implicit_rate_one_and_gives_the_other_rate(db: Database) -> None:
    _seed(db, "2995-03-09", {"ZZA": "4"})

    result = cross_rate(db, "EUR", "ZZA", "2995-03-09")

    assert result.from_rate == Decimal(1)
    assert result.to_rate == Decimal("4")
    assert result.ratio == Decimal("4")


def test_eur_as_to_currency_gives_the_reciprocal_of_the_stored_rate(db: Database) -> None:
    _seed(db, "2995-03-09", {"ZZA": "4"})

    result = cross_rate(db, "ZZA", "EUR", "2995-03-09")

    assert result.from_rate == Decimal("4")
    assert result.to_rate == Decimal(1)
    with localcontext() as context:
        context.prec = 60
        expected = Decimal(1) / Decimal("4")
    assert result.ratio.quantize(Decimal("1e-12")) == expected.quantize(Decimal("1e-12"))


def test_identical_stored_currencies_have_exact_ratio_one(db: Database) -> None:
    _seed(db, "2995-04-09", {"ZZA": "7.123"})

    assert cross_rate(db, "ZZA", "ZZA", "2995-04-09").ratio == Decimal(1)


def test_identical_eur_currencies_have_exact_ratio_one(db: Database) -> None:
    _seed(db, "2995-04-09", {"ZZA": "7.123"})

    assert cross_rate(db, "EUR", "EUR", "2995-04-09").ratio == Decimal(1)


def test_none_date_uses_the_latest_publication(db: Database) -> None:
    _seed(db, "2995-06-01", {"ZZA": "2"})
    _seed(db, "2995-06-02", {"ZZA": "8"})

    result = cross_rate(db, "EUR", "ZZA", None)

    assert result.date == "2995-06-02"
    assert result.ratio == Decimal("8")


def test_requested_date_before_the_newer_publication_uses_the_older_one(db: Database) -> None:
    _seed(db, "2995-06-01", {"ZZA": "2"})
    _seed(db, "2995-06-03", {"ZZA": "8"})

    result = cross_rate(db, "EUR", "ZZA", "2995-06-02")

    assert result.date == "2995-06-01"
    assert result.ratio == Decimal("2")


def test_non_eur_currency_missing_on_the_effective_date_raises_rate_not_found(db: Database) -> None:
    _seed(db, "2995-05-09", {"ZZA": "2"})

    with pytest.raises(RateNotFound):
        cross_rate(db, "ZZA", "ZZQ", "2995-05-09")


def test_missing_source_currency_raises_rate_not_found_in_either_direction(db: Database) -> None:
    _seed(db, "2995-05-09", {"ZZA": "2"})

    with pytest.raises(RateNotFound):
        cross_rate(db, "ZZQ", "ZZA", "2995-05-09")


def test_eur_to_a_missing_currency_raises_rate_not_found(db: Database) -> None:
    _seed(db, "2995-05-09", {"ZZA": "2"})

    with pytest.raises(RateNotFound):
        cross_rate(db, "EUR", "ZZQ", "2995-05-09")


def test_a_date_before_every_publication_raises_rate_not_found(db: Database) -> None:
    _seed(db, "2995-05-09", {"ZZA": "2"})

    with pytest.raises(RateNotFound):
        cross_rate(db, "ZZA", "EUR", "1900-01-01")


def test_an_empty_store_raises_rate_not_found_for_the_latest_publication(db: Database) -> None:
    with pytest.raises(RateNotFound):
        cross_rate(db, "EUR", "ZZA", None)
