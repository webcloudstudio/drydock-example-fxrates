"""rates.store_history: exact text storage, replacement of the same date and currency, and counts."""

from __future__ import annotations

from collections.abc import Iterator

from fxrates_app.rates import store_history
from persistence.testing import db_session


def _stored(db, day: str) -> dict[str, str]:
    return {row.currency: row.rate for row in db.rates.list_by_date(date=day)}


def test_rate_text_is_stored_exactly_including_trailing_zero() -> None:
    with db_session() as db:
        store_history(db, [("2999-03-01", "ZZA", "1.10"), ("2999-03-01", "ZZB", "0.943")])

        assert _stored(db, "2999-03-01") == {"ZZA": "1.10", "ZZB": "0.943"}


def test_stored_rate_reads_back_as_str_not_float() -> None:
    with db_session() as db:
        store_history(db, [("2999-03-02", "ZZA", "160.0")])

        (row,) = db.rates.list_by_date(date="2999-03-02")
        assert row.rate == "160.0"
        assert isinstance(row.rate, str)


def test_returns_distinct_date_count_and_entry_count() -> None:
    entries = [
        ("2999-03-03", "ZZA", "1.0"),
        ("2999-03-03", "ZZB", "2.0"),
        ("2999-03-04", "ZZA", "3.0"),
    ]
    with db_session() as db:
        assert store_history(db, entries) == (2, 3)


def test_returns_zero_counts_for_no_entries() -> None:
    with db_session() as db:
        assert store_history(db, []) == (0, 0)
        assert db.rates.list_by_date(date="2999-03-05") == []


def test_single_entry_returns_one_date_and_one_rate() -> None:
    with db_session() as db:
        assert store_history(db, [("2999-03-06", "ZZA", "7.25")]) == (1, 1)


def test_accepts_a_one_shot_iterable() -> None:
    def generate() -> Iterator[tuple[str, str, str]]:
        yield ("2999-03-07", "ZZA", "4.5")
        yield ("2999-03-07", "ZZB", "5.5")

    with db_session() as db:
        assert store_history(db, generate()) == (1, 2)
        assert _stored(db, "2999-03-07") == {"ZZA": "4.5", "ZZB": "5.5"}


def test_loading_the_same_entries_twice_leaves_one_row_per_pair() -> None:
    entries = [("2999-03-08", "ZZA", "2.5"), ("2999-03-08", "ZZB", "3.75")]
    with db_session() as db:
        store_history(db, entries)
        before = [(r.date, r.currency, r.rate) for r in db.rates.list_by_date(date="2999-03-08")]
        total_before = len(db.rates.list_all())

        store_history(db, entries)

        after = [(r.date, r.currency, r.rate) for r in db.rates.list_by_date(date="2999-03-08")]
        assert after == before
        assert len(db.rates.list_all()) == total_before


def test_changed_value_replaces_the_stored_rate() -> None:
    with db_session() as db:
        store_history(db, [("2999-03-09", "ZZA", "5.5")])

        store_history(db, [("2999-03-09", "ZZA", "5.6001")])

        assert _stored(db, "2999-03-09") == {"ZZA": "5.6001"}


def test_replacement_leaves_other_currencies_on_the_same_date_untouched() -> None:
    with db_session() as db:
        store_history(db, [("2999-03-10", "ZZA", "1.1"), ("2999-03-10", "ZZB", "9.9")])

        store_history(db, [("2999-03-10", "ZZA", "1.2")])

        assert _stored(db, "2999-03-10") == {"ZZA": "1.2", "ZZB": "9.9"}


def test_replacement_does_not_duplicate_the_pair_in_list_all() -> None:
    with db_session() as db:
        store_history(db, [("2999-03-11", "ZZA", "1.0")])
        store_history(db, [("2999-03-11", "ZZA", "2.0")])

        matching = [r for r in db.rates.list_all() if (r.date, r.currency) == ("2999-03-11", "ZZA")]
        assert [r.rate for r in matching] == ["2.0"]
