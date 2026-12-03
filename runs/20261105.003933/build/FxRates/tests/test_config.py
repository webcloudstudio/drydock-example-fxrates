"""Behavior of the database location resolution in fxrates_app.config."""

from __future__ import annotations

from collections.abc import Callable

from fxrates_app.config import database_dsn


def test_database_url_wins_over_database_path(database_env: Callable[..., None]) -> None:
    database_env(url="primary.db", path="fallback.db")

    assert database_dsn() == "primary.db"


def test_database_path_used_when_database_url_unset(database_env: Callable[..., None]) -> None:
    database_env(path="fallback.db")

    assert database_dsn() == "fallback.db"


def test_default_path_used_when_both_unset(database_env: Callable[..., None]) -> None:
    database_env()

    assert database_dsn() == "data/app.db"


def test_empty_database_url_is_skipped(database_env: Callable[..., None]) -> None:
    database_env(url="", path="fallback.db")

    assert database_dsn() == "fallback.db"


def test_empty_database_path_is_skipped(database_env: Callable[..., None]) -> None:
    database_env(url="", path="")

    assert database_dsn() == "data/app.db"


def test_sqlite_url_is_returned_unchanged(database_env: Callable[..., None]) -> None:
    database_env(url="sqlite://primary.db", path="fallback.db")

    assert database_dsn() == "sqlite://primary.db"


def test_absolute_path_is_returned_unchanged(database_env: Callable[..., None]) -> None:
    database_env(path="/var/lib/fxrates/app.db")

    assert database_dsn() == "/var/lib/fxrates/app.db"


def test_resolution_reads_environment_at_call_time(database_env: Callable[..., None]) -> None:
    database_env()
    first = database_dsn()

    database_env(path="later.db")

    assert first == "data/app.db"
    assert database_dsn() == "later.db"
