"""``fxrates serve``: run the JSON API on 127.0.0.1 in the foreground.

Before binding, ``check_store`` confirms the selected store exists and declares a ``rates`` table.
It never creates or initializes anything: a missing or empty file is refused without being opened,
so no database file or directory appears. ``run`` serves ``app_server.main:app`` with uvicorn and
returns normally after SIGTERM or SIGINT.
"""

from __future__ import annotations

import contextlib
import signal
from collections.abc import Iterator
from pathlib import Path

import uvicorn

from app_server.main import app
from persistence import PersistenceError, open_database

__all__ = ["DEFAULT_PORT", "HOST", "StoreNotReady", "check_store", "run"]

HOST = "127.0.0.1"
DEFAULT_PORT = 8000
SERVED_TABLE = "rates"


class StoreNotReady(Exception):
    """The selected store is missing, empty, or lacks the ``rates`` table."""


def check_store(dsn: str) -> None:
    """Raise ``StoreNotReady`` unless ``dsn`` names an existing store that declares ``rates``.

    A file-backed store that is missing or zero bytes is refused before it is opened, because
    opening a SQLite file can write to it. Anything else is opened once, read for the table's
    columns, and closed; the table is read by its declared name, not by any SQL written here.
    """
    location = _file_location(dsn)
    if location is not None:
        if not location.is_file():
            raise StoreNotReady(f"store {location} does not exist; run 'fxrates init' first")
        if location.stat().st_size == 0:
            raise StoreNotReady(f"store {location} is empty; run 'fxrates init' first")
    try:
        database = open_database(dsn)
    except PersistenceError as exc:
        raise StoreNotReady(f"store {dsn} cannot be opened: {exc}") from exc
    try:
        cursor = database.driver.connect().cursor()
        try:
            columns = database.driver.existing_columns(cursor, SERVED_TABLE)
        finally:
            cursor.close()
    except Exception as exc:  # noqa: BLE001 - every driver failure is a refusal to serve
        raise StoreNotReady(f"store {dsn} cannot be read: {exc}") from exc
    finally:
        database.close()
    if columns is None:
        raise StoreNotReady(f"store {dsn} has no {SERVED_TABLE} table; run 'fxrates init' first")


def run(port: int) -> None:
    """Serve the application on ``HOST:port`` in the foreground until SIGTERM or SIGINT."""
    config = uvicorn.Config(app, host=HOST, port=port, log_config=None)
    _StopOnSignal(config).run()


def _file_location(dsn: str) -> Path | None:
    """The file a DSN names, or ``None`` for a non-file engine or an in-memory store."""
    scheme, separator, remainder = dsn.partition("://")
    if not separator:
        return Path(dsn)
    if scheme.lower() != "sqlite" or remainder in ("", ":memory:"):
        return None
    return Path(remainder)


class _StopOnSignal(uvicorn.Server):
    """uvicorn stops on SIGTERM but then re-raises the signal, which ends the process by that
    signal rather than with exit status 0. This override stops the server and returns normally."""

    @contextlib.contextmanager
    def capture_signals(self) -> Iterator[None]:
        originals = {sig: signal.signal(sig, self.handle_exit) for sig in (signal.SIGINT, signal.SIGTERM)}
        try:
            yield
        finally:
            for sig, handler in originals.items():
                signal.signal(sig, handler)
