"""ecb.parse_history: valid files parse verbatim; any rule violation rejects the whole file."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from ecb import History, RejectedFile, parse_history

ROOT = Path(__file__).resolve().parent.parent
SUPPLIED_VALID = ROOT / "sources" / "eurofxref-hist_2025-01.csv"
SUPPLIED_BAD = ROOT / "sources" / "eurofxref-hist_bad.csv"

GOOD_HEADER = ["Date", "USD", "JPY", ""]
GOOD_ROW = ["2025-02-04", "1.0345", "160.12", ""]


def build(header: list[str], rows: list[list[str]]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        writer.writerow(row)
    return buffer.getvalue()


# --- valid files -----------------------------------------------------------------------------


def test_every_non_na_value_becomes_an_entry_with_text_kept_verbatim() -> None:
    text = build(
        ["Date", "USD", "JPY", "GBP", ""],
        [["2025-01-30", "1.0400", "160.30", "N/A", ""]],
    )

    result = parse_history(text)

    assert result.entries == [
        ("2025-01-30", "USD", "1.0400"),
        ("2025-01-30", "JPY", "160.30"),
    ]


def test_na_value_produces_no_entry() -> None:
    text = build(["Date", "USD", ""], [["2025-01-30", "N/A", ""]])

    result = parse_history(text)

    assert result.entries == []


def test_dates_counts_only_dates_with_at_least_one_rate() -> None:
    text = build(
        ["Date", "USD", "JPY", ""],
        [
            ["2025-01-30", "1.0", "N/A", ""],
            ["2025-01-29", "N/A", "N/A", ""],
            ["2025-01-28", "N/A", "161.5", ""],
        ],
    )

    result = parse_history(text)

    assert result.dates == 2
    assert len(result.entries) == 2


def test_header_only_file_is_valid_with_no_entries_and_no_dates() -> None:
    result = parse_history(build(["Date", "USD", "JPY", ""], []))

    assert result.entries == []
    assert result.dates == 0


def test_header_without_trailing_comma_is_accepted() -> None:
    text = build(["Date", "USD"], [["2025-01-30", "1.0"]])

    assert parse_history(text).entries == [("2025-01-30", "USD", "1.0")]


def test_trailing_empty_field_is_ignored_in_header_and_rows() -> None:
    text = build(GOOD_HEADER, [["2025-02-04", "1.0345", "160.12", ""]])

    assert parse_history(text).entries == [
        ("2025-02-04", "USD", "1.0345"),
        ("2025-02-04", "JPY", "160.12"),
    ]


def test_returned_object_exposes_entries_and_dates() -> None:
    result = parse_history(build(GOOD_HEADER, [GOOD_ROW]))

    assert isinstance(result, History)
    assert result.dates == 1


def test_supplied_january_file_matches_its_own_non_na_cells() -> None:
    text = SUPPLIED_VALID.read_text(encoding="utf-8")
    rows = list(csv.reader(io.StringIO(text)))
    header = rows[0]
    expected = set()
    dates = set()
    for row in rows[1:]:
        for index in range(1, len(header)):
            if header[index] and row[index] != "N/A":
                expected.add((row[0], header[index], row[index]))
                dates.add(row[0])

    result = parse_history(text)

    assert set(result.entries) == expected
    assert len(result.entries) == len(expected)
    assert result.dates == len(dates)


def test_supplied_january_file_has_22_dates_and_176_rates() -> None:
    result = parse_history(SUPPLIED_VALID.read_text(encoding="utf-8"))

    assert result.dates == 22
    assert len(result.entries) == 176
    assert all(currency != "HRK" for _, currency, _ in result.entries)


def test_supplied_bad_file_is_rejected_as_a_whole() -> None:
    with pytest.raises(RejectedFile):
        parse_history(SUPPLIED_BAD.read_text(encoding="utf-8"))


# --- header rules ----------------------------------------------------------------------------


@pytest.mark.parametrize(
    "header",
    [
        ["Day", "USD", "JPY", ""],
        ["date", "USD", "JPY", ""],
        ["Date", "usd", "JPY", ""],
        ["Date", "USDX", "JPY", ""],
        ["Date", "US", "JPY", ""],
        ["Date", "USD", "", "JPY"],
        ["Date", "USD", "USD", ""],
    ],
    ids=[
        "wrong first field",
        "lowercase first field",
        "lowercase currency",
        "four letter currency",
        "two letter currency",
        "empty middle currency",
        "repeated currency",
    ],
)
def test_invalid_header_is_rejected(header: list[str]) -> None:
    with pytest.raises(RejectedFile):
        parse_history(build(header, [GOOD_ROW]))


def test_empty_text_is_rejected() -> None:
    with pytest.raises(RejectedFile):
        parse_history("")


# --- row rules -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "row",
    [
        ["2025-02-03", "1.0274", ""],
        ["2025-02-03", "1.0274", "159.01", "", "9.9"],
    ],
    ids=["too few fields", "too many fields"],
)
def test_wrong_field_count_rejects_the_file(row: list[str]) -> None:
    with pytest.raises(RejectedFile):
        parse_history(build(GOOD_HEADER, [GOOD_ROW, row]))


def test_blank_line_is_a_wrong_field_count() -> None:
    text = build(GOOD_HEADER, [GOOD_ROW]) + "\n"

    with pytest.raises(RejectedFile):
        parse_history(text)


@pytest.mark.parametrize(
    "date",
    [
        "2025-2-03",
        "2025-02-30",
        "2025-13-01",
        "2025/02/03",
        "03-02-2025",
        "2025-02-03T00:00",
        "",
    ],
    ids=["unpadded", "impossible day", "month thirteen", "slashes", "day first", "timestamp", "empty"],
)
def test_malformed_or_impossible_date_rejects_the_file(date: str) -> None:
    with pytest.raises(RejectedFile):
        parse_history(build(GOOD_HEADER, [GOOD_ROW, [date, "1.0274", "159.01", ""]]))


def test_repeated_date_rejects_the_file() -> None:
    with pytest.raises(RejectedFile):
        parse_history(build(GOOD_HEADER, [GOOD_ROW, ["2025-02-04", "1.0274", "159.01", ""]]))


@pytest.mark.parametrize(
    "value",
    ["1.0x", "0", "0.000", "-1.5", ".5", "1.", "", "1,5", " 1.0", "1e3", "+1.0"],
    ids=[
        "letter",
        "zero",
        "zero with decimals",
        "negative",
        "leading dot",
        "trailing dot",
        "empty",
        "comma decimal",
        "leading space",
        "exponent",
        "plus sign",
    ],
)
def test_invalid_value_rejects_the_file(value: str) -> None:
    with pytest.raises(RejectedFile):
        parse_history(build(GOOD_HEADER, [GOOD_ROW, ["2025-02-03", value, "159.01", ""]]))


def test_invalid_later_row_rejects_even_when_first_row_is_valid() -> None:
    with pytest.raises(RejectedFile):
        parse_history(
            build(
                GOOD_HEADER,
                [GOOD_ROW, ["2025-02-03", "1.0274", "159.01", ""], ["2025-02-02", "x", "1", ""]],
            )
        )


def test_rejection_produces_no_partial_result() -> None:
    text = build(GOOD_HEADER, [GOOD_ROW, ["2025-02-03", "bad", "159.01", ""]])

    with pytest.raises(RejectedFile):
        parse_history(text)


def test_rejected_file_is_an_exception() -> None:
    assert issubclass(RejectedFile, Exception)
