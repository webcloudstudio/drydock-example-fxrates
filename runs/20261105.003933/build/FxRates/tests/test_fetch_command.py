"""``fxrates fetch``: download through the replaceable function, unpack the CSV, load it like ``load``.

Every test stubs ``fxrates_app.fetch.download_archive`` so no network connection is opened. Each
test runs against its own store under ``tmp_path``; rates are read back through ``open_database``.
"""

from __future__ import annotations

import csv
import io
import zipfile
from collections.abc import Callable
from pathlib import Path
from unittest import mock

import pytest

from cli import registry
from cli.errors import EXIT_OK, EXIT_OPERATIONAL, EXIT_REJECTED_FILE, EXIT_USAGE
from cli.testing import cli_runner
from fxrates_app import fetch
from fxrates_app.config import database_dsn
from persistence import open_database


def _csv_text(header: list[str], rows: list[list[str]]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        writer.writerow(row)
    return buf.getvalue()


def _zip_bytes(member: str, text: str) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as bundle:
        bundle.writestr(member, text)
    return buf.getvalue()


def _archive(text: str) -> bytes:
    return _zip_bytes(fetch.ARCHIVE_MEMBER, text)


def _read_rates(dsn: str) -> list[tuple[str, str, str]]:
    db = open_database(dsn)
    try:
        return [(row.date, row.currency, row.rate) for row in db.rates.list_all()]
    finally:
        db.close()


@pytest.fixture
def store(database_env: Callable[..., None], tmp_path: Path) -> str:
    """An initialized, empty store private to this test; returns its DSN."""
    database_env(path=str(tmp_path / "fetch.db"))
    assert cli_runner("init")[0] == EXIT_OK
    return database_dsn()


# --- registration and usage ------------------------------------------------------------------


def test_fetch_is_registered_as_a_command() -> None:
    assert registry.lookup("fetch") is not None


def test_fetch_with_an_argument_is_a_usage_error_and_does_not_download(store: str) -> None:
    with mock.patch("fxrates_app.fetch.download_archive") as stub:
        code, out, err = cli_runner("fetch", "unexpected")

    assert code == EXIT_USAGE
    assert out == ""
    assert err != ""
    assert stub.call_count == 0
    assert _read_rates(store) == []


# --- successful loads ------------------------------------------------------------------------


def test_fetch_calls_the_download_function_exactly_once(store: str) -> None:
    payload = _archive(_csv_text(["Date", "ZZF", ""], []))

    with mock.patch("fxrates_app.fetch.download_archive", return_value=payload) as stub:
        code, _, _ = cli_runner("fetch")

    assert code == EXIT_OK
    assert stub.call_count == 1


def test_fetch_reports_stored_counts_on_stdout(store: str) -> None:
    text = _csv_text(
        ["Date", "ZZA", "ZZB", ""],
        [["2999-04-03", "1.25", "160.0", ""], ["2999-04-02", "1.5", "N/A", ""]],
    )

    with mock.patch("fxrates_app.fetch.download_archive", return_value=_archive(text)):
        code, out, _ = cli_runner("fetch")

    assert code == EXIT_OK
    assert out == "dates,rates\n2,3\n"


def test_fetch_stores_every_non_na_rate_as_published_text(store: str) -> None:
    text = _csv_text(
        ["Date", "ZZA", "ZZB", ""],
        [["2999-04-03", "1.25", "160.0", ""], ["2999-04-02", "1.5", "N/A", ""]],
    )

    with mock.patch("fxrates_app.fetch.download_archive", return_value=_archive(text)):
        cli_runner("fetch")

    assert _read_rates(store) == [
        ("2999-04-02", "ZZA", "1.5"),
        ("2999-04-03", "ZZA", "1.25"),
        ("2999-04-03", "ZZB", "160.0"),
    ]


def test_fetch_of_an_empty_history_stores_nothing_and_reports_zero(store: str) -> None:
    text = _csv_text(["Date", "ZZA", ""], [])

    with mock.patch("fxrates_app.fetch.download_archive", return_value=_archive(text)):
        code, out, _ = cli_runner("fetch")

    assert code == EXIT_OK
    assert out == "dates,rates\n0,0\n"
    assert _read_rates(store) == []


def test_fetch_twice_with_the_same_archive_leaves_the_same_rates(store: str) -> None:
    text = _csv_text(["Date", "ZZA", ""], [["2999-04-02", "1.5", ""]])

    with mock.patch("fxrates_app.fetch.download_archive", return_value=_archive(text)):
        first = cli_runner("fetch")
        second = cli_runner("fetch")

    assert first[0] == second[0] == EXIT_OK
    assert _read_rates(store) == [("2999-04-02", "ZZA", "1.5")]


def test_fetch_and_load_of_the_same_csv_produce_the_same_output_and_rates(
    store: str, tmp_path: Path
) -> None:
    text = _csv_text(["Date", "ZZA", "ZZB", ""], [["2999-05-01", "1.1", "N/A", ""]])
    path = tmp_path / "same.csv"
    path.write_text(text, encoding="utf-8", newline="")

    load_code, load_out, _ = cli_runner("load", str(path))
    loaded_rates = _read_rates(store)
    with mock.patch("fxrates_app.fetch.download_archive", return_value=_archive(text)):
        fetch_code, fetch_out, _ = cli_runner("fetch")

    assert load_code == fetch_code == EXIT_OK
    assert load_out == fetch_out == "dates,rates\n1,1\n"
    assert _read_rates(store) == loaded_rates == [("2999-05-01", "ZZA", "1.1")]


# --- rejected and failing downloads ----------------------------------------------------------


def test_rejected_csv_exits_3_with_nothing_on_stdout_and_nothing_stored(store: str) -> None:
    text = _csv_text(["Date", "ZZA", ""], [["2999-04-02", "not-a-rate", ""]])

    with mock.patch("fxrates_app.fetch.download_archive", return_value=_archive(text)):
        code, out, err = cli_runner("fetch")

    assert code == EXIT_REJECTED_FILE
    assert out == ""
    assert err != ""
    assert _read_rates(store) == []


def test_download_failure_exits_1_and_stores_nothing(store: str) -> None:
    with mock.patch("fxrates_app.fetch.download_archive", side_effect=OSError("network unreachable")):
        code, out, err = cli_runner("fetch")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert err != ""
    assert _read_rates(store) == []


def test_download_timeout_exits_1_and_stores_nothing(store: str) -> None:
    with mock.patch("fxrates_app.fetch.download_archive", side_effect=TimeoutError("timed out")):
        code, out, _ = cli_runner("fetch")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert _read_rates(store) == []


@pytest.mark.parametrize("failure", [RuntimeError("boom"), ValueError("bad response")])
def test_download_raising_any_exception_exits_1_and_stores_nothing(store: str, failure: Exception) -> None:
    with mock.patch("fxrates_app.fetch.download_archive", side_effect=failure):
        code, out, err = cli_runner("fetch")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert err.count("\n") == 1
    assert _read_rates(store) == []


def test_downloaded_bytes_that_are_not_a_zip_exit_1_and_store_nothing(store: str) -> None:
    with mock.patch("fxrates_app.fetch.download_archive", return_value=b"<html>not a zip</html>"):
        code, out, _ = cli_runner("fetch")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert _read_rates(store) == []


def test_archive_without_the_history_csv_exits_1_and_stores_nothing(store: str) -> None:
    payload = _zip_bytes("other.csv", _csv_text(["Date", "ZZA", ""], [["2999-04-02", "1.5", ""]]))

    with mock.patch("fxrates_app.fetch.download_archive", return_value=payload):
        code, out, _ = cli_runner("fetch")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert _read_rates(store) == []


# --- archive extraction and download, without a connection -----------------------------------


def test_extract_csv_text_returns_the_member_text() -> None:
    text = _csv_text(["Date", "ZZA", ""], [["2999-04-02", "1.5", ""]])

    assert fetch.extract_csv_text(_archive(text)) == text


def test_extract_csv_text_rejects_non_utf8_member() -> None:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as bundle:
        bundle.writestr(fetch.ARCHIVE_MEMBER, b"\xff\xfe\xfa")

    with pytest.raises(fetch.ArchiveError):
        fetch.extract_csv_text(buf.getvalue())


def test_download_archive_fetches_the_ecb_url_with_a_finite_timeout() -> None:
    response = mock.MagicMock()
    response.__enter__.return_value.read.return_value = b"PK-bytes"
    response.__exit__.return_value = False

    with mock.patch("fxrates_app.fetch.urlopen", return_value=response) as opener:
        data = fetch.download_archive()

    assert data == b"PK-bytes"
    assert opener.call_count == 1
    args, kwargs = opener.call_args
    assert args[0] == "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"
    assert kwargs["timeout"] == 60
