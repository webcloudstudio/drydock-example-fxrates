"""Rates published on one effective date: every stored rate of the latest publication on or before a date.

Rates are returned as the stored text, never converted through a float. Nothing is cached: each
call reads the repository.
"""

from __future__ import annotations

from fxrates_app.effective import effective_date
from fxrates_app.summary import BASE_CURRENCY
from persistence import Database

__all__ = ["rates_on"]


def rates_on(db: Database, requested: str) -> dict[str, object] | None:
    """Return the publication for ``requested``, or ``None`` when none is on or before it."""
    effective = effective_date(db, requested)
    if effective is None:
        return None
    return _publication(db, effective, requested)


def latest(db: Database) -> dict[str, object] | None:
    """Return the latest stored publication, or ``None`` when the store holds no rates."""
    effective = effective_date(db, None)
    if effective is None:
        return None
    return _publication(db, effective, "latest")


def _publication(db: Database, effective: str, requested: str) -> dict[str, object]:
    rates = {row.currency: row.rate for row in db.rates.list_by_date(date=effective)}
    return {"date": effective, "requested": requested, "base": BASE_CURRENCY, "rates": rates}
