---
drydock_blueprint_id: 66657a4a-c3bd-4ba9-88f7-a0778436a379
drydock_core_id: 66657a4a-c3bd-4ba9-88f7-a0778436a379
---
# FEATURE: Init

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | The fxrates init command creates missing tables and indexes and preserves existing data. |
| Depends On | FEATURE-CliEntry.md, DATABASE.md |
| Provides | fxrates init |
| Consumes | persistence.initialize_database, fxrates_app.config.database_dsn, cli.main |

## Purpose

Initialize the selected store so later commands and the server can use it.

## Behavior

- `fxrates init` calls `persistence.initialize_database(database_dsn())`, closes the returned
  database, prints nothing to standard output, and exits `0`.
- It creates the parent directory of a database file path when that directory is missing.
- A second init succeeds and every stored rate is unchanged. Init never drops tables, deletes records,
  or migrates existing tables.
- Opening a database never initializes it.

## Database Interface

- None — persistence is owned by DATABASE.md.

## Programmatic Acceptance

=== AC init-creates-store ===
Intent: Init on a missing store, including a missing parent directory, exits 0 with empty standard output and leaves a usable store file that accepts a rate round trip.
Requires: executable=python3; scope=test

import os
from drydock_acceptance import database_environment
from cli.testing import cli_runner
from fxrates_app.config import database_dsn
from persistence import open_database

def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)

date = "2999-01-02"
currency = "ZZA"
rate = "0.943"

with database_environment(url="nested/inner/init.db") as root:
    assert not os.path.exists(root / "nested" / "inner" / "init.db")
    code, out, err = cli_runner("init")
    assert code == 0
    assert out == ""
    assert os.path.isfile(root / "nested" / "inner" / "init.db")

    db = open_database(database_dsn())
    try:
        db.rates.replace_rate(date=date, currency=currency, rate=rate)
        rows = db.rates.list_by_date(date=date)
        assert [(field(r, "currency"), field(r, "rate")) for r in rows] == [(currency, rate)]
    finally:
        db.close()
=== END AC init-creates-store ===

=== AC init-repeat-preserves ===
Intent: A second init succeeds and every previously stored rate is unchanged, so init never drops or deletes data.
Requires: executable=python3; scope=test

from drydock_acceptance import database_environment
from cli.testing import cli_runner
from fxrates_app.config import database_dsn
from persistence import open_database

def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)

seeded = [("2999-02-03", "ZZA", "1.0393"), ("2999-02-03", "ZZB", "160.30"), ("2999-02-04", "ZZA", "7.5")]

with database_environment(url="repeat.db") as root:
    code, out, err = cli_runner("init")
    assert code == 0
    assert out == ""

    db = open_database(database_dsn())
    try:
        for d, c, r in seeded:
            db.rates.replace_rate(date=d, currency=c, rate=r)
    finally:
        db.close()

    code, out, err = cli_runner("init")
    assert code == 0
    assert out == ""

    db = open_database(database_dsn())
    try:
        rows = db.rates.list_all()
        got = [(field(r, "date"), field(r, "currency"), field(r, "rate")) for r in rows]
    finally:
        db.close()
    assert got == sorted(seeded)
=== END AC init-repeat-preserves ===

=== AC open-does-not-initialize ===
Intent: Opening a store that was never initialized does not create the rates table, so a query against it fails; only init creates tables.
Requires: executable=python3; scope=test

from drydock_acceptance import database_environment
from fxrates_app.config import database_dsn
from persistence import open_database

with database_environment(url="never-initialized.db") as root:
    failed = False
    try:
        db = open_database(database_dsn())
        try:
            db.rates.list_all()
        finally:
            db.close()
    except Exception:
        failed = True
    assert failed
=== END AC open-does-not-initialize ===

## User Acceptance

- None.

## Guardrails

- Init never drops tables, deletes records, or migrates existing table definitions.
- Init prints nothing to standard output.
- Application code never authors SQL or reads the schema script directly.
