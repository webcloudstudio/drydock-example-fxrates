"""Shared FastAPI dependencies.

``get_database`` opens the store for a single request and closes it afterwards. Nothing read
from the store is kept between requests, so a load made after one request is visible to the next.
Routes receive the store through ``Depends(get_database)``; tests replace it with
``app.dependency_overrides``.
"""

from __future__ import annotations

from collections.abc import Iterator

from fastapi import Depends
from typing import Annotated

from fxrates_app.config import database_dsn
from persistence import Database, open_database

__all__ = ["DatabaseDep", "get_database"]


def get_database() -> Iterator[Database]:
    database = open_database(database_dsn())
    try:
        yield database
    finally:
        database.close()


DatabaseDep = Annotated[Database, Depends(get_database)]
"""Annotation for a route parameter that receives the per-request store."""
