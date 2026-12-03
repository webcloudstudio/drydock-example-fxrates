"""Read-side summaries of the stored rates: currencies, store statistics, and a currency history.

These functions hold the business rules and have no HTTP dependency. Every value is computed from
rows read through the repository on each call; nothing is cached or hardcoded. Rates stay as the
published text and are compared and averaged only through ``decimal``.
"""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal, localcontext

from persistence import Database

__all__ = ["BASE_CURRENCY", "UnknownCurrency", "currencies", "history", "stats"]

BASE_CURRENCY = "EUR"
_MEAN_QUANTUM = Decimal("0.000001")
_MEAN_PRECISION = 60


class UnknownCurrency(LookupError):
    """No stored rate exists for the currency at all; the HTTP boundary maps this to 404."""


def currencies(db: Database) -> list[str]:
    """Each currency with at least one stored rate, once, ascending."""
    return sorted({row.currency for row in db.rates.list_all()})


def stats(db: Database) -> dict[str, int | str | None]:
    """Counts of stored rows and distinct dates, and the first and last stored dates."""
    rows = db.rates.list_all()
    days = sorted({row.date for row in rows})
    return {
        "dates": len(days),
        "rates": len(rows),
        "first": days[0] if days else None,
        "last": days[-1] if days else None,
    }


def history(db: Database, code: str, start: str | None, end: str | None) -> dict[str, object]:
    """Summarize one currency's stored rates over an optional inclusive period.

    ``points`` is ascending by date and carries each rate as stored. ``min`` and ``max`` are the
    stored text of the smallest and largest rate by value. ``mean`` is the exact mean rounded half
    to even to six decimals and written with six decimals. With no points in the period, count is 0
    and the summary values are ``None``. A currency with no stored rate at all raises
    ``UnknownCurrency``, whatever the period.
    """
    # The repository compares every argument it is given, so an omitted bound must not be passed.
    bounds = {name: value for name, value in (("start_date", start), ("end_date", end)) if value is not None}
    rows = db.rates.list_by_currency(currency=code, **bounds)
    if not rows and not db.rates.list_by_currency(currency=code):
        raise UnknownCurrency(code)
    points = [{"date": row.date, "rate": row.rate} for row in rows]
    summary: dict[str, object] = {
        "currency": code,
        "base": BASE_CURRENCY,
        "count": len(rows),
        "min": None,
        "max": None,
        "mean": None,
        "points": points,
    }
    if not rows:
        return summary
    summary["min"] = min((row.rate for row in rows), key=Decimal)
    summary["max"] = max((row.rate for row in rows), key=Decimal)
    summary["mean"] = _mean_text([Decimal(row.rate) for row in rows])
    return summary


def _mean_text(values: list[Decimal]) -> str:
    with localcontext() as context:
        context.prec = _MEAN_PRECISION
        mean = (sum(values, Decimal(0)) / len(values)).quantize(_MEAN_QUANTUM, rounding=ROUND_HALF_EVEN)
    return f"{mean:.6f}"
