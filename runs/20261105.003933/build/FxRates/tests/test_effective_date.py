"""``effective_date``: the latest stored publication on or before a requested date.

Each test uses its own store under ``tmp_path`` and reads publications back through the repository.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

from fxrates_app.config import database_dsn
from fxrates_app.effective import effective_date
from persistence import Database, initialize_database


@pytest.fixture
def db(database_env: Callable[..., None], tmp_path: Path) -> Iterator[Database]:
    database_env(path=str(tmp_path / "effective.db"))
    database = initialize_database(database_dsn())
    try:
        yield database
    finally:
        database.close()


def _seed(db: Database, *days: str) -> None:
    for day in days:
        db.rates.replace_rate(date=day, currency="ZZA", rate="1.5")


def test_exact_publication_date_resolves_to_itself(db: Database) -> None:
    _seed(db, "2025-01-02", "2025-01-06")

    assert effective_date(db, "2025-01-06") == "2025-01-06"


def test_non_publication_day_falls_back_to_the_previous_publication(db: Database) -> None:
    _seed(db, "2025-01-02", "2025-01-06")

    assert effective_date(db, "2025-01-04") == "2025-01-02"


def test_date_after_every_publication_resolves_to_the_latest(db: Database) -> None:
    _seed(db, "2025-01-02", "2025-01-06")

    assert effective_date(db, "2030-12-31") == "2025-01-06"


def test_date_before_every_publication_resolves_to_none(db: Database) -> None:
    _seed(db, "2025-01-02")

    assert effective_date(db, "1900-01-01") is None


def test_empty_store_resolves_to_none_for_any_date(db: Database) -> None:
    assert effective_date(db, "2025-01-02") is None
    assert effective_date(db, None) is None


def test_unbounded_request_resolves_to_the_latest_publication(db: Database) -> None:
    _seed(db, "2025-01-02", "2025-07-01", "2025-03-03")

    assert effective_date(db, None) == "2025-07-01"


def test_publication_stored_after_a_call_is_seen_by_the_next_call(db: Database) -> None:
    _seed(db, "2025-08-01")
    assert effective_date(db, "2025-08-09") == "2025-08-01"

    _seed(db, "2025-08-04")

    assert effective_date(db, "2025-08-09") == "2025-08-04"
    assert effective_date(db, None) == "2025-08-04"


def test_boundary_request_on_the_day_before_a_publication_excludes_it(db: Database) -> None:
    _seed(db, "2025-01-06")

    assert effective_date(db, "2025-01-05") is None
