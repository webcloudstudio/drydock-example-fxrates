---
drydock_blueprint_id: 5bc3b555-4413-4ba2-b130-be2eec51d5c8
drydock_core_id: 5bc3b555-4413-4ba2-b130-be2eec51d5c8
---
# FEATURE: CLI Help

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Every fxrates command and the top-level executable print defined help text and exit 0. |
| Depends On | FEATURE-CliUsage.md |
| Consumes | fxrates init, fxrates load, fxrates fetch, fxrates serve |

## Purpose

A user can discover the command line from the executable itself. `fxrates --help` and `fxrates <command> --help` for `init`, `load`, `fetch` and `serve` each print non-empty help text on standard output and exit 0.

## Behavior

- Help requests are answered before any database, network, or file access.
- Help text is written to standard output and the exit status is `0`.
- Every registered command carries its own help text, so a command added without help text is a defect.

## Database Interface

- None — persistence is owned by FEATURE-Init.md and FEATURE-LoadCommand.md.

## Programmatic Acceptance

=== AC cli-help-top-level ===
Intent: The top-level --help request exits 0 and prints non-empty help text on standard output.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("--help")
assert code == 0
assert out.strip() != ""
=== END AC cli-help-top-level ===

=== AC cli-help-each-command ===
Intent: Each of init, load, fetch and serve answers --help with exit 0 and non-empty standard output.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

for command in ("init", "load", "fetch", "serve"):
    code, out, err = cli_runner(command, "--help")
    assert code == 0, command
    assert out.strip() != "", command
=== END AC cli-help-each-command ===

=== AC cli-help-no-database-access ===
Intent: Help requests never open or create a database: with the store pointed at a path whose parent directory does not exist, every help request still exits 0 and no directory or file is created.
Requires: executable=python3; scope=test

from drydock_acceptance import database_environment
from cli.testing import cli_runner

with database_environment(url="missing/app.db") as root:
    for args in (("--help",), ("init", "--help"), ("load", "--help"), ("fetch", "--help"), ("serve", "--help")):
        code, out, err = cli_runner(*args)
        assert code == 0, args
        assert out.strip() != "", args
    assert not (root / "missing").exists()
=== END AC cli-help-no-database-access ===

=== AC cli-help-no-network-access ===
Intent: fetch --help never calls the download function; the download is replaced by a recorder and must stay uncalled.
Requires: executable=python3; scope=test

import fetch
from cli.testing import cli_runner

calls = []

def recorder(*args, **kwargs):
    calls.append((args, kwargs))
    raise RuntimeError("download must not be called for help")

original = fetch.download_archive
fetch.download_archive = recorder
try:
    code, out, err = cli_runner("fetch", "--help")
    assert code == 0
    assert out.strip() != ""
finally:
    fetch.download_archive = original
assert calls == []
=== END AC cli-help-no-network-access ===

## User Acceptance

- None.

## Guardrails

- Help output goes to standard output and the exit status is 0.
- Help never opens the database and never opens a network connection.
