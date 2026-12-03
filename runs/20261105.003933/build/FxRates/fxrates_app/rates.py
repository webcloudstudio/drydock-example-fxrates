"""Rate storage: the only write path from parsed ECB data into the ``rates`` table.

Rates are stored as the published text, unchanged. Nothing here converts a rate to a float or
a Decimal. Callers pass only validated entries (see ``ecb.parse_history``), so a rejected file
never reaches this module.
"""

from __future__ import annotations

from collections.abc import Iterable

from persistence import Database

__all__ = ["store_history"]


def store_history(db: Database, entries: Iterable[tuple[str, str, str]]) -> tuple[int, int]:
    """Store ``(date, currency, rate_text)`` entries, replacing any rate stored for the same pair.

    Returns ``(dates, rates)``: the number of distinct dates and the number of entries supplied.
    Entries are consumed once, after the caller has validated the whole file.
    """
    items = list(entries)
    for day, currency, rate in items:
        db.rates.replace_rate(date=day, currency=currency, rate=rate)
    dates = len({day for day, _, _ in items})
    return dates, len(items)
