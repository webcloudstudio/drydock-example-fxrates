---
drydock_blueprint_id: ab35cb06-f46f-435b-92b7-18e616bdc025
drydock_core_id: ab35cb06-f46f-435b-92b7-18e616bdc025
---
# FEATURE: Load Unreadable File

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Report an unreadable, missing, or non-decodable load file as an operational failure with exit status 1. |
| Depends On | FEATURE-LoadCommand.md |
| Provides | fxrates load read failure |
| Consumes | fxrates load |

## Purpose

When `fxrates load` cannot read its file, the failure is operational (exit 1), not a validation rejection (exit 3). Any `OSError` raised while opening or reading the path, and any `UnicodeDecodeError` while decoding it, exits 1. Stdout stays empty, one diagnostic line goes to stderr, and nothing is stored. The read happens before any database open or write.

## Programmatic Acceptance

=== AC load-missing-file ===
Intent: A path that does not exist exits 1 with nothing on stdout and stores nothing new.
Requires: executable=python3; scope=test

import os
import tempfile
from cli.testing import cli_runner
from persistence.testing import db_session

with db_session() as db:
    before = [(r.date, r.currency, r.rate) for r in db.rates.list_all()]

with tempfile.TemporaryDirectory() as d:
    missing = os.path.join(d, "no-such-file.csv")
    code, out, err = cli_runner("load", missing)
    assert code == 1
    assert out == ""

with db_session() as db:
    after = [(r.date, r.currency, r.rate) for r in db.rates.list_all()]
assert before == after
=== END AC load-missing-file ===

=== AC load-directory-path ===
Intent: A path naming a directory cannot be read and exits 1 with nothing on stdout.
Requires: executable=python3; scope=test

import tempfile
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    code, out, err = cli_runner("load", d)
    assert code == 1
    assert out == ""
=== END AC load-directory-path ===

=== AC load-undecodable-file ===
Intent: A file whose bytes are not valid text exits 1, not 3, with nothing on stdout.
Requires: executable=python3; scope=test

import os
import tempfile
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "binary.csv")
    with open(p, "wb") as f:
        f.write(b"\xff\xfe\x00\xff")
    code, out, err = cli_runner("load", p)
    assert code == 1
    assert out == ""
=== END AC load-undecodable-file ===

## User Acceptance

- None.

## Guardrails

- Exit 1 is for read failures only; exit 3 is reserved for validation rejection.
- No rate is stored when the file cannot be read.
