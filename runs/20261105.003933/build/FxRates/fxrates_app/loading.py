"""Shared load pipeline: validate a whole ECB history file, then store it.

``fxrates load`` and ``fxrates fetch`` both call ``load_csv_text``. The text is parsed and
validated in full before the store is opened, so a rejected file performs no write and does
not even create the store.
"""

from __future__ import annotations

from ecb import parse_history
from fxrates_app.config import database_dsn
from fxrates_app.rates import store_history
from persistence import open_database

__all__ = ["load_csv_text"]


def load_csv_text(text: str) -> tuple[int, int]:
    """Validate ``text`` as an ECB history file and store it; return ``(dates, rates)``.

    Raises ``ecb.RejectedFile`` for an invalid file, before any store access. Persistence
    errors propagate to the caller unchanged.
    """
    history = parse_history(text)
    db = open_database(database_dsn())
    try:
        return store_history(db, history.entries)
    finally:
        db.close()
