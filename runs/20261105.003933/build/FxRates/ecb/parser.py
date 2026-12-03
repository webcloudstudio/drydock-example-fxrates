"""Parse an ECB euro reference rate history CSV. A pure function: no database, no floats.

The whole text is validated before anything is returned. A file that breaks any rule raises
``RejectedFile``; a partial result is never produced. Rate text is kept exactly as published.
"""

from __future__ import annotations

import csv
import datetime
import io
import re
from dataclasses import dataclass
from decimal import Decimal

__all__ = ["History", "RejectedFile", "parse_history"]

NO_RATE = "N/A"
HEADER_DATE = "Date"

_DATE_SHAPE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_CURRENCY = re.compile(r"[A-Z]{3}")
_RATE = re.compile(r"[0-9]+(\.[0-9]+)?")


class RejectedFile(Exception):
    """The file violates a rule; nothing from it may be stored."""


@dataclass(frozen=True)
class History:
    """Result of a valid file.

    ``entries`` holds ``(date, currency, rate)`` for every non-``N/A`` value, in file order.
    ``dates`` counts the dates that have at least one entry.
    """

    entries: list[tuple[str, str, str]]
    dates: int


def parse_history(text: str) -> History:
    """Validate and parse the whole ECB history text, or raise ``RejectedFile``."""
    rows = list(csv.reader(io.StringIO(text)))
    if not rows:
        raise RejectedFile("file is empty; expected a header line")

    currencies = _header_currencies(rows[0])
    width = len(rows[0])

    entries: list[tuple[str, str, str]] = []
    seen_dates: set[str] = set()
    dates_with_rates = 0

    for number, row in enumerate(rows[1:], start=2):
        if len(row) != width:
            raise RejectedFile(f"line {number}: expected {width} fields, found {len(row)}")
        day = _checked_date(row[0], number)
        if day in seen_dates:
            raise RejectedFile(f"line {number}: date {day} is repeated")
        seen_dates.add(day)

        row_entries = []
        for currency, value in zip(currencies, row[1 : 1 + len(currencies)], strict=True):
            if value == NO_RATE:
                continue
            _checked_rate(value, number, currency)
            row_entries.append((day, currency, value))
        if row_entries:
            dates_with_rates += 1
            entries.extend(row_entries)

    return History(entries=entries, dates=dates_with_rates)


def _header_currencies(header: list[str]) -> list[str]:
    """Return the currency codes of a header; the ECB's trailing empty field is ignored."""
    if not header or header[0] != HEADER_DATE:
        raise RejectedFile(f"header must begin with {HEADER_DATE!r}")
    fields = header[1:]
    if fields and fields[-1] == "":
        fields = fields[:-1]
    for field in fields:
        if not _CURRENCY.fullmatch(field):
            raise RejectedFile(f"header field {field!r} is not a three-letter uppercase currency code")
    if len(set(fields)) != len(fields):
        raise RejectedFile("header repeats a currency code")
    return fields


def _checked_date(value: str, number: int) -> str:
    if not _DATE_SHAPE.fullmatch(value):
        raise RejectedFile(f"line {number}: date {value!r} is not YYYY-MM-DD")
    try:
        datetime.date.fromisoformat(value)
    except ValueError as exc:
        raise RejectedFile(f"line {number}: date {value!r} is not a calendar date") from exc
    return value


def _checked_rate(value: str, number: int, currency: str) -> None:
    if not _RATE.fullmatch(value):
        raise RejectedFile(f"line {number}: {currency} value {value!r} is not a decimal number")
    if Decimal(value).is_zero():
        raise RejectedFile(f"line {number}: {currency} value {value!r} is zero")
