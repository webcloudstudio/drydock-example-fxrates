"""Effective publication date: the latest stored date on or before a requested date.

The ECB publishes on working days only, so a request for ``D`` uses the latest stored publication
date not after ``D``. Every date-based route and the conversion logic share this one rule.
Nothing is cached: each call reads the repository.
"""

from __future__ import annotations

from persistence import Database

__all__ = ["effective_date"]


def effective_date(db: Database, requested: str | None) -> str | None:
    """Return the latest stored ISO date ``<= requested``, or ``None`` when there is none.

    ``requested=None`` applies no upper bound and returns the latest stored date, or ``None``
    when the store is empty. ISO ``YYYY-MM-DD`` strings compare correctly, so no parsing is done.
    The caller maps ``None`` to HTTP 404.
    """
    dates = [row.date for row in db.rates.list_all()]
    if requested is not None:
        dates = [day for day in dates if day <= requested]
    return max(dates, default=None)
