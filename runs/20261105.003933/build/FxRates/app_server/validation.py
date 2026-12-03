"""Shared request validators for route parameters.

Each type carries only a validator and no ``Path`` or ``Query`` marker, so it works as a path
or query parameter. A failed validator is reported by FastAPI as status 422.
"""

from __future__ import annotations

import datetime
import re
from typing import Annotated

from pydantic import AfterValidator

__all__ = ["Amount", "IsoDate", "OptionalIsoDate"]

_ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_AMOUNT = re.compile(r"[0-9]+(\.[0-9]+)?")


def _check_iso_date(value: str) -> str:
    if not _ISO_DATE.fullmatch(value):
        raise ValueError("date must match YYYY-MM-DD")
    # fromisoformat raises ValueError for impossible dates such as 2025-02-30.
    datetime.date.fromisoformat(value)
    return value


def _check_optional_iso_date(value: str | None) -> str | None:
    if value is None:
        return None
    return _check_iso_date(value)


def _check_amount(value: str) -> str:
    if not _AMOUNT.fullmatch(value):
        raise ValueError("amount must match [0-9]+(\\.[0-9]+)?")
    return value


IsoDate = Annotated[str, AfterValidator(_check_iso_date)]
"""A string in YYYY-MM-DD form that is a real calendar date."""

OptionalIsoDate = Annotated[str | None, AfterValidator(_check_optional_iso_date)]
"""An IsoDate, or None when the parameter is omitted."""

Amount = Annotated[str, AfterValidator(_check_amount)]
"""Digits with an optional fractional part, kept as the string given."""
