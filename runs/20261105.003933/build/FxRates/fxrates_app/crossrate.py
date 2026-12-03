"""Exact cross-rate computation with EUR as the implicit base of 1.

Every stored rate is units of a currency per euro. The ratio between two currencies on the
effective date is ``to_rate / from_rate``, computed with ``decimal`` and left unrounded: rounding
belongs to the caller at the output boundary. Rates are parsed from their stored text, never from
floats.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, localcontext

from fxrates_app.effective import effective_date
from persistence import Database

__all__ = ["BASE_CURRENCY", "CrossRate", "RateNotFound", "cross_rate"]

BASE_CURRENCY = "EUR"
_RATIO_PRECISION = 60


class RateNotFound(LookupError):
    """No publication applies, or a currency has no rate on the effective date."""


@dataclass(frozen=True)
class CrossRate:
    """The rates of two currencies on one effective date and their exact ratio.

    ``ratio`` is ``to_rate / from_rate``: the amount of ``to`` that one unit of ``from`` buys.
    """

    date: str
    from_rate: Decimal
    to_rate: Decimal
    ratio: Decimal


def cross_rate(db: Database, from_code: str, to_code: str, date: str | None) -> CrossRate:
    """Return the exact rates and ratio on the effective date for ``date`` (``None``: latest).

    Raises ``RateNotFound`` when no publication is on or before ``date``, or when a non-EUR
    currency has no rate on the effective date.
    """
    effective = effective_date(db, date)
    if effective is None:
        raise RateNotFound(f"no publication on or before {date or 'the latest date'}")
    rates = {row.currency: Decimal(row.rate) for row in db.rates.list_by_date(date=effective)}
    from_rate = _rate_of(from_code, rates, effective)
    to_rate = _rate_of(to_code, rates, effective)
    with localcontext() as context:
        context.prec = _RATIO_PRECISION
        ratio = to_rate / from_rate
    return CrossRate(date=effective, from_rate=from_rate, to_rate=to_rate, ratio=ratio)


def _rate_of(code: str, rates: dict[str, Decimal], effective: str) -> Decimal:
    if code == BASE_CURRENCY:
        return Decimal(1)
    try:
        return rates[code]
    except KeyError:
        raise RateNotFound(f"{code} has no rate on {effective}") from None
