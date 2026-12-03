"""``fxrates load``: stored counts, exit codes, rejected files, and the shared load pipeline.

Every test runs against its own store under ``tmp_path``; the store is created with ``init``
and rates are read back through ``open_database``.
"""

from __future__ import annotations

import csv
from collections.abc import Callable
from pathlib import Path

import pytest

from cli import registry
from cli.errors import EXIT_OK, EXIT_OPERATIONAL, EXIT_REJECTED_FILE, EXIT_USAGE
from cli.testing import cli_runner
from ecb import RejectedFile
from fxrates_app.config import database_dsn
from fxrates_app.loading import load_csv_text
from persistence import open_database

ROOT = Path(__file__).resolve().parent.parent
SUPPLIED_VALID = ROOT / "sources" / "eurofxref-hist_2025-01.csv"
SUPPLIED_BAD = ROOT / "sources" / "eurofxref-hist_bad.csv"


def _write_csv(path: Path, header: list[str], rows: list[list[str]]) -> Path:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            writer.writerow(row)
    return path


def _read_rates(dsn: str) -> list[tuple[str, str, str]]:
    db = open_database(dsn)
    try:
        return [(row.date, row.currency, row.rate) for row in db.rates.list_all()]
    finally:
        db.close()


@pytest.fixture
def store(database_env: Callable[..., None], tmp_path: Path) -> str:
    """An initialized, empty store private to this test; returns its DSN."""
    database_env(path=str(tmp_path / "load.db"))
    assert cli_runner("init")[0] == EXIT_OK
    return database_dsn()


# --- registration and usage ------------------------------------------------------------------


def test_load_is_registered_as_a_command() -> None:
    assert registry.lookup("load") is not None


def test_load_without_a_file_argument_is_a_usage_error(store: str) -> None:
    code, out, err = cli_runner("load")

    assert code == EXIT_USAGE
    assert out == ""
    assert err != ""


def test_load_with_two_file_arguments_is_a_usage_error_and_stores_nothing(
    store: str, tmp_path: Path
) -> None:
    first = _write_csv(tmp_path / "a.csv", ["Date", "ZZA", ""], [["2999-04-01", "1.5", ""]])
    second = _write_csv(tmp_path / "b.csv", ["Date", "ZZA", ""], [["2999-04-02", "1.6", ""]])

    code, out, _ = cli_runner("load", str(first), str(second))

    assert code == EXIT_USAGE
    assert out == ""
    assert _read_rates(store) == []


def test_missing_file_is_an_operational_error_and_stores_nothing(store: str, tmp_path: Path) -> None:
    code, out, err = cli_runner("load", str(tmp_path / "absent.csv"))

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert err != ""
    assert _read_rates(store) == []


# --- valid files -----------------------------------------------------------------------------


def test_valid_file_reports_stored_counts_on_stdout(store: str, tmp_path: Path) -> None:
    path = _write_csv(
        tmp_path / "hist.csv",
        ["Date", "ZZA", "ZZB", ""],
        [["2999-04-03", "1.25", "160.0", ""], ["2999-04-02", "1.5", "N/A", ""]],
    )

    code, out, _ = cli_runner("load", str(path))

    assert code == EXIT_OK
    assert out == "dates,rates\n2,3\n"


def test_valid_file_stores_every_non_na_rate_as_published_text(store: str, tmp_path: Path) -> None:
    path = _write_csv(
        tmp_path / "hist.csv",
        ["Date", "ZZA", "ZZB", ""],
        [["2999-04-03", "1.25", "160.0", ""], ["2999-04-02", "1.5", "N/A", ""]],
    )

    cli_runner("load", str(path))

    assert _read_rates(store) == [
        ("2999-04-02", "ZZA", "1.5"),
        ("2999-04-03", "ZZA", "1.25"),
        ("2999-04-03", "ZZB", "160.0"),
    ]


def test_na_values_are_not_stored(store: str, tmp_path: Path) -> None:
    path = _write_csv(tmp_path / "hist.csv", ["Date", "ZZA", ""], [["2999-04-04", "N/A", ""]])

    assert cli_runner("load", str(path))[0] == EXIT_OK

    assert _read_rates(store) == []


def test_header_only_file_reports_zero_counts_and_exits_zero(store: str, tmp_path: Path) -> None:
    path = _write_csv(tmp_path / "hist.csv", ["Date", "ZZA", ""], [])

    code, out, _ = cli_runner("load", str(path))

    assert code == EXIT_OK
    assert out == "dates,rates\n0,0\n"


def test_loading_the_same_file_twice_reports_the_same_output_and_keeps_rows(
    store: str, tmp_path: Path
) -> None:
    path = _write_csv(tmp_path / "hist.csv", ["Date", "ZZA", "ZZB", ""], [["2999-04-05", "3.5", "4.25", ""]])

    first = cli_runner("load", str(path))
    rows_after_first = _read_rates(store)
    second = cli_runner("load", str(path))

    assert first == (EXIT_OK, "dates,rates\n1,2\n", "")
    assert second == first
    assert _read_rates(store) == rows_after_first == [
        ("2999-04-05", "ZZA", "3.5"),
        ("2999-04-05", "ZZB", "4.25"),
    ]


def test_reloading_a_changed_value_replaces_the_stored_rate(store: str, tmp_path: Path) -> None:
    original = _write_csv(tmp_path / "one.csv", ["Date", "ZZA", ""], [["2999-04-06", "2.5", ""]])
    corrected = _write_csv(tmp_path / "two.csv", ["Date", "ZZA", ""], [["2999-04-06", "2.6", ""]])
    cli_runner("load", str(original))

    assert cli_runner("load", str(corrected))[0] == EXIT_OK

    assert _read_rates(store) == [("2999-04-06", "ZZA", "2.6")]


def test_supplied_january_file_reports_its_counts_and_stores_them(store: str) -> None:
    code, out, _ = cli_runner("load", str(SUPPLIED_VALID))

    assert code == EXIT_OK
    assert out == "dates,rates\n22,176\n"
    assert len(_read_rates(store)) == 176


# --- rejected files --------------------------------------------------------------------------


def test_rejected_file_exits_three_with_empty_stdout_and_one_stderr_line(
    store: str, tmp_path: Path
) -> None:
    path = _write_csv(tmp_path / "bad.csv", ["Date", "ZZA", ""], [["2999-04-07", "1.0x", ""]])

    code, out, err = cli_runner("load", str(path))

    assert code == EXIT_REJECTED_FILE == 3
    assert out == ""
    assert len(err.splitlines()) == 1


def test_rejected_file_stores_nothing_even_when_its_first_row_is_valid(store: str, tmp_path: Path) -> None:
    path = _write_csv(
        tmp_path / "bad.csv",
        ["Date", "ZZA", ""],
        [["2999-04-12", "1.5", ""], ["2999-04-11", "1.0x", ""]],
    )

    assert cli_runner("load", str(path))[0] == EXIT_REJECTED_FILE

    assert _read_rates(store) == []


def test_repeated_date_is_rejected_with_exit_three_and_stores_nothing(store: str, tmp_path: Path) -> None:
    path = _write_csv(
        tmp_path / "dup.csv",
        ["Date", "ZZA", ""],
        [["2999-04-15", "1.5", ""], ["2999-04-15", "1.6", ""]],
    )

    code, out, _ = cli_runner("load", str(path))

    assert code == EXIT_REJECTED_FILE
    assert out == ""
    assert _read_rates(store) == []


def test_supplied_bad_file_is_rejected_and_stores_nothing(store: str) -> None:
    code, out, _ = cli_runner("load", str(SUPPLIED_BAD))

    assert code == EXIT_REJECTED_FILE
    assert out == ""
    assert _read_rates(store) == []


def test_non_utf8_file_is_an_operational_failure_with_exit_one(store: str, tmp_path: Path) -> None:
    path = tmp_path / "latin.csv"
    path.write_bytes("Date,ZZA,\n2999-04-16,\xff,\n".encode("latin-1"))

    code, out, err = cli_runner("load", str(path))

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert len(err.splitlines()) == 1
    assert _read_rates(store) == []


def test_undecodable_bytes_exit_one_not_three(store: str, tmp_path: Path) -> None:
    path = tmp_path / "binary.csv"
    path.write_bytes(b"\xff\xfe\x00\xff")

    code, out, _ = cli_runner("load", str(path))

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert _read_rates(store) == []


def test_missing_file_reports_one_stderr_line_and_exits_one(store: str, tmp_path: Path) -> None:
    code, out, err = cli_runner("load", str(tmp_path / "absent.csv"))

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert len(err.splitlines()) == 1


def test_directory_path_is_an_operational_failure_with_exit_one(store: str, tmp_path: Path) -> None:
    code, out, err = cli_runner("load", str(tmp_path))

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert len(err.splitlines()) == 1
    assert _read_rates(store) == []


def test_rejected_file_does_not_create_the_store(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    target = tmp_path / "never-created.db"
    database_env(path=str(target))
    path = _write_csv(tmp_path / "bad.csv", ["Date", "ZZA", ""], [["2999-04-17", "0", ""]])

    assert cli_runner("load", str(path))[0] == EXIT_REJECTED_FILE

    assert not target.exists()


# --- shared pipeline -------------------------------------------------------------------------


def test_load_csv_text_stores_a_valid_text_and_returns_counts(store: str) -> None:
    text = "Date,ZZA,ZZB,\n2999-04-18,1.1,N/A,\n2999-04-17,2.2,3.3,\n"

    assert load_csv_text(text) == (2, 3)

    assert _read_rates(store) == [
        ("2999-04-17", "ZZA", "2.2"),
        ("2999-04-17", "ZZB", "3.3"),
        ("2999-04-18", "ZZA", "1.1"),
    ]


def test_load_csv_text_returns_zero_counts_for_header_only_text(store: str) -> None:
    assert load_csv_text("Date,ZZA,\n") == (0, 0)


def test_load_csv_text_raises_for_a_rejected_text_and_stores_nothing(store: str) -> None:
    with pytest.raises(RejectedFile):
        load_csv_text("Date,ZZA,\n2999-04-19,1.1,\n2999-04-19,1.2,\n")

    assert _read_rates(store) == []


def test_load_csv_text_accepts_crlf_line_endings(store: str) -> None:
    assert load_csv_text("Date,ZZA,\r\n2999-04-20,1.7,\r\n") == (1, 1)

    assert _read_rates(store) == [("2999-04-20", "ZZA", "1.7")]

