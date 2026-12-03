"""Runtime configuration: the single boundary that resolves the database location.

Resolution order: ``DATABASE_URL``, then ``DATABASE_PATH``, then ``data/app.db``.
A variable that is unset or empty is skipped. The returned value is passed unchanged
to ``persistence.open_database``, which selects the engine from its form.
"""

from __future__ import annotations

import os

DATABASE_URL_ENV = "DATABASE_URL"
DATABASE_PATH_ENV = "DATABASE_PATH"
DEFAULT_DATABASE_PATH = "data/app.db"


def database_dsn() -> str:
    """Return the database location, read from the environment at call time."""
    url = os.environ.get(DATABASE_URL_ENV, "")
    if url:
        return url
    path = os.environ.get(DATABASE_PATH_ENV, "")
    if path:
        return path
    return DEFAULT_DATABASE_PATH
