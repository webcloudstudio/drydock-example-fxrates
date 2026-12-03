"""``fxrates init``: creates a missing store, repeats safely, and never removes stored rates."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from cli import registry
from cli.errors import EXIT_OK, EXIT_OPERATIONAL, EXIT_USAGE
from cli.testing import cli_runner
from fxrates_app.config import database_dsn
from persistence import open_database


def _store_rates(dsn: str, rows: list[tuple[str, str, str]]) -> None:
    db = open_database(dsn)
    try:
        for day, currency, rate in rows:
            db.rates.replace_rate(date=day, currency=currency, rate=rate)
    finally:
        db.close()


def _read_rates(dsn: str) -> list[tuple[str, str, str]]:
    db = open_database(dsn)
    try:
        return [(row.date, row.currency, row.rate) for row in db.rates.list_all()]
    finally:
        db.close()


def test_init_is_registered_as_a_command() -> None:
    assert registry.lookup("init") is not None


def test_init_on_missing_nested_store_exits_zero_with_empty_stdout(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    target = tmp_path / "nested" / "inner" / "init.db"
    database_env(url=str(target))
    assert not target.exists()

    code, out, _ = cli_runner("init")

    assert code == EXIT_OK
    assert out == ""
    assert target.is_file()


def test_init_store_accepts_a_rate_round_trip(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "app.db"))
    assert cli_runner("init")[0] == EXIT_OK

    _store_rates(database_dsn(), [("2999-01-02", "ZZA", "0.943")])

    assert _read_rates(database_dsn()) == [("2999-01-02", "ZZA", "0.943")]


def test_init_creates_the_store_at_the_default_location_when_unset(
    database_env: Callable[..., None], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    database_env()
    monkeypatch.chdir(tmp_path)

    assert cli_runner("init")[0] == EXIT_OK
    assert (tmp_path / "data" / "app.db").is_file()


def test_second_init_succeeds_and_keeps_every_stored_rate(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "repeat.db"))
    assert cli_runner("init")[0] == EXIT_OK
    seeded = [("2999-02-03", "ZZA", "1.0393"), ("2999-02-03", "ZZB", "160.30"), ("2999-02-04", "ZZA", "7.5")]
    _store_rates(database_dsn(), seeded)

    code, out, _ = cli_runner("init")

    assert code == EXIT_OK
    assert out == ""
    assert _read_rates(database_dsn()) == sorted(seeded)


def test_init_applied_many_times_is_idempotent(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "many.db"))
    assert cli_runner("init")[0] == EXIT_OK
    seeded = [("2999-03-01", "ZZA", "2.5")]
    _store_rates(database_dsn(), seeded)

    for _ in range(3):
        assert cli_runner("init")[0] == EXIT_OK

    assert _read_rates(database_dsn()) == seeded


def test_init_on_a_store_with_no_rates_leaves_it_empty(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "empty.db"))

    assert cli_runner("init")[0] == EXIT_OK
    assert _read_rates(database_dsn()) == []


def test_opening_an_uninitialized_store_does_not_create_tables(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "never.db"))

    db = open_database(database_dsn())
    try:
        with pytest.raises(Exception):
            db.rates.list_all()
    finally:
        db.close()


def test_init_with_extra_arguments_is_a_usage_error(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "usage.db"))

    code, out, _ = cli_runner("init", "--force")

    assert code == EXIT_USAGE
    assert out == ""
    assert not (tmp_path / "usage.db").exists()


def test_init_fails_with_operational_code_when_parent_is_a_file(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    blocker = tmp_path / "blocker"
    blocker.write_text("not a directory", encoding="utf-8")
    database_env(path=str(blocker / "app.db"))

    code, out, _ = cli_runner("init")

    assert code == EXIT_OPERATIONAL
    assert out == ""
