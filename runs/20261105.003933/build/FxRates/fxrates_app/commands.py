"""Application command handlers and their registration with the CLI registry.

Each handler takes the arguments that follow the command name and returns an exit code.
Diagnostics go to standard error; a successful ``init`` prints nothing.
"""

from __future__ import annotations

import argparse
import sqlite3
import sys

from cli import registry
from cli.errors import EXIT_OK, EXIT_REJECTED_FILE, EXIT_USAGE, OperationalError
from ecb import RejectedFile
from fxrates_app import fetch as ecb_fetch
from fxrates_app import serve as ecb_serve
from fxrates_app.config import database_dsn
from fxrates_app.loading import load_csv_text
from persistence import PersistenceError, initialize_database

__all__ = ["fetch", "init", "load", "register_commands", "serve"]

INIT_USAGE = "usage: fxrates init"
LOAD_USAGE = "usage: fxrates load <csv>"
FETCH_USAGE = "usage: fxrates fetch"

HELP_FLAGS = ("-h", "--help")

INIT_HELP = """usage: fxrates init

Create the missing tables and indexes in the selected store, then exit 0.
The store is DATABASE_URL, else DATABASE_PATH, else data/app.db. Existing data is kept.
Prints nothing on success.

options:
  -h, --help  show this help message and exit
"""

LOAD_HELP = """usage: fxrates load <csv>

Validate one ECB history CSV file and store its rates in the selected store.
Prints "dates,rates" and the stored counts on success. A rejected file exits 3 and stores
nothing. A file that cannot be read exits 1 and stores nothing.

positional arguments:
  csv         path to an ECB eurofxref history CSV file

options:
  -h, --help  show this help message and exit
"""

FETCH_HELP = """usage: fxrates fetch

Download the ECB euro reference rate history archive, then validate and store its CSV
exactly as 'fxrates load' does. Takes no arguments. A network or archive failure exits 1;
a rejected CSV exits 3. Nothing is stored unless the whole file validates.

options:
  -h, --help  show this help message and exit
"""


def _wants_help(args: list[str]) -> bool:
    return bool(args) and args[0] in HELP_FLAGS


def _print_help(text: str) -> int:
    sys.stdout.write(text)
    return EXIT_OK


def init(args: list[str]) -> int:
    """Create missing tables and indexes in the selected store, preserving existing data."""
    if _wants_help(args):
        return _print_help(INIT_HELP)
    if args:
        print(INIT_USAGE, file=sys.stderr)
        return EXIT_USAGE
    try:
        database = initialize_database(database_dsn())
    except (PersistenceError, OSError, sqlite3.Error) as exc:
        raise OperationalError(f"init failed: {exc}") from exc
    database.close()
    return EXIT_OK


def load(args: list[str]) -> int:
    """Validate and store one ECB history file; print ``dates,rates`` with the stored counts.

    A rejected file exits 3 with one stderr line, nothing on stdout, and nothing stored.
    A file that cannot be read (missing, a directory, or not UTF-8) is an operational failure:
    exit 1 with one stderr line, nothing on stdout, and nothing stored.
    """
    if _wants_help(args):
        return _print_help(LOAD_HELP)
    if len(args) != 1:
        print(LOAD_USAGE, file=sys.stderr)
        return EXIT_USAGE
    path = args[0]
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except UnicodeDecodeError as exc:
        raise OperationalError(f"cannot read {path}: file is not UTF-8 text ({exc.reason})") from exc
    except OSError as exc:
        raise OperationalError(f"cannot read {path}: {exc}") from exc
    try:
        dates, rates = load_csv_text(text)
    except RejectedFile as exc:
        print(f"fxrates: load: rejected {path}: {exc}", file=sys.stderr)
        return EXIT_REJECTED_FILE
    except (PersistenceError, OSError, sqlite3.Error) as exc:
        raise OperationalError(f"load failed: {exc}") from exc
    print("dates,rates")
    print(f"{dates},{rates}")
    return EXIT_OK


def fetch(args: list[str]) -> int:
    """Download the ECB history archive, then load its CSV exactly as ``load`` does.

    Takes no arguments; an extra argument is a usage error and nothing is downloaded. A network
    or archive failure is an operational failure (exit 1). A rejected CSV exits 3. Nothing is
    stored unless the whole file validates.
    """
    if _wants_help(args):
        return _print_help(FETCH_HELP)
    if args:
        print(FETCH_USAGE, file=sys.stderr)
        return EXIT_USAGE
    try:
        archive = ecb_fetch.download_archive()
    except Exception as exc:  # any failure to obtain the archive is an operational failure
        raise OperationalError(f"fetch failed: cannot download {ecb_fetch.ARCHIVE_URL}: {exc}") from exc
    try:
        text = ecb_fetch.extract_csv_text(archive)
    except ecb_fetch.ArchiveError as exc:
        raise OperationalError(f"fetch failed: {exc}") from exc
    except Exception as exc:  # zipfile can raise other errors for a damaged or unsupported archive
        raise OperationalError(f"fetch failed: downloaded archive is unusable: {exc}") from exc
    try:
        dates, rates = load_csv_text(text)
    except RejectedFile as exc:
        print(f"fxrates: fetch: rejected {ecb_fetch.ARCHIVE_MEMBER}: {exc}", file=sys.stderr)
        return EXIT_REJECTED_FILE
    except (PersistenceError, OSError, sqlite3.Error) as exc:
        raise OperationalError(f"fetch failed: {exc}") from exc
    print("dates,rates")
    print(f"{dates},{rates}")
    return EXIT_OK


def serve(args: list[str]) -> int:
    """Run the JSON API on 127.0.0.1 in the foreground until SIGTERM; exit 0 on a clean stop.

    ``--port`` defaults to 8000 and must be an integer in 0-65535; anything else is a usage error
    (exit 2). The selected store must already exist with a ``rates`` table; otherwise the command
    exits 1 before binding, creating nothing.
    """
    parser = argparse.ArgumentParser(prog="fxrates serve", add_help=True)
    parser.add_argument("--port", type=int, default=ecb_serve.DEFAULT_PORT)
    namespace = parser.parse_args(args)
    if not 0 <= namespace.port <= 65535:
        parser.error(f"--port must be between 0 and 65535, not {namespace.port}")
    try:
        ecb_serve.check_store(database_dsn())
    except ecb_serve.StoreNotReady as exc:
        raise OperationalError(f"serve failed: {exc}") from exc
    try:
        ecb_serve.run(namespace.port)
    except OSError as exc:
        raise OperationalError(f"serve failed: cannot listen on 127.0.0.1:{namespace.port}: {exc}") from exc
    return EXIT_OK


def register_commands() -> None:
    """Register every application command with the CLI. Registering twice is harmless."""
    registry.register("init", init, "Create missing tables and indexes; keep existing data")
    registry.register("load", load, "Validate and store an ECB history CSV file")
    registry.register("fetch", fetch, "Download the ECB history archive and load it")
    registry.register("serve", serve, "Serve the JSON API on 127.0.0.1 in the foreground")
