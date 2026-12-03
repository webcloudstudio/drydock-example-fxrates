---
drydock_blueprint_id: 2e325ade-510b-4db4-935c-46c4682e6e94
drydock_core_id: 2e325ade-510b-4db4-935c-46c4682e6e94
---
# FEATURE: CLI Usage Errors

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Every usage error of the fxrates executable exits 2 with nothing on standard output. |
| Depends On | FEATURE-CliEntry.md, FEATURE-Init.md, FEATURE-LoadCommand.md, FEATURE-Fetch.md, FEATURE-ServeCommand.md |
| Consumes | fxrates init, fxrates load, fxrates fetch, fxrates serve, cli.main |

## Purpose

Usage errors are a distinct class of failure with their own exit status, `2`, separate from operational failure (`1`) and a rejected file (`3`). This feature verifies that every registered command follows the convention and fixes any command that does not.

## Behavior

| Case | Exit | Standard output | Standard error |
|------|------|-----------------|----------------|
| No command given | 2 | empty | one diagnostic |
| Unknown command | 2 | empty | one diagnostic |
| Wrong argument count for `init`, `load`, `fetch` or `serve` | 2 | empty | one diagnostic |
| `serve --port` with a value that is not an integer | 2 | empty | one diagnostic |

- Usage errors are detected before any database or network access.
- Parser errors, including those raised by `argparse`, are converted into the return value `2` by `cli.main`; they never escape as `SystemExit` with another status.
- Diagnostics go to standard error only and are never compared.

## Database Interface

- None — persistence is owned by FEATURE-Init.md and FEATURE-LoadCommand.md.

## Programmatic Acceptance

=== AC cli-usage-no-command ===
Intent: Invoking the executable with no command is a usage error: exit 2 with nothing on standard output.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner()
assert code == 2
assert out == ""
assert err.strip() != ""
=== END AC cli-usage-no-command ===

=== AC cli-usage-unknown-command ===
Intent: A command name that is not registered is a usage error: exit 2 with nothing on standard output.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

name = "frobnicate"
code, out, err = cli_runner(name)
assert code == 2
assert out == ""
assert err.strip() != ""
=== END AC cli-usage-unknown-command ===

=== AC cli-usage-argument-counts ===
Intent: Each of init, load, fetch and serve refuses a wrong number of arguments with exit 2 and empty standard output; the cases cover too few and too many.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

cases = [
    ("init", "extra"),
    ("load",),
    ("load", "first.csv", "second.csv"),
    ("fetch", "extra"),
    ("serve", "extra"),
]
for args in cases:
    code, out, err = cli_runner(*args)
    assert code == 2, args
    assert out == "", args
    assert err.strip() != "", args
=== END AC cli-usage-argument-counts ===

=== AC cli-usage-port-not-integer ===
Intent: serve --port rejects values that are not integers, including a decimal, with exit 2 before anything is bound.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

for value in ("notaport", "12.5", ""):
    code, out, err = cli_runner("serve", "--port", value)
    assert code == 2, value
    assert out == "", value
    assert err.strip() != "", value
=== END AC cli-usage-port-not-integer ===

=== AC cli-usage-valid-call-not-refused ===
Intent: A correctly formed command is not treated as a usage error: init against a fresh scratch store exits 0 with nothing on standard output.
Requires: executable=python3; scope=test

from drydock_acceptance import database_environment
from cli.testing import cli_runner

with database_environment(url="usage.db") as root:
    code, out, err = cli_runner("init")
    assert code == 0
    assert out == ""
    assert (root / "usage.db").exists()
=== END AC cli-usage-valid-call-not-refused ===

## User Acceptance

- None.

## Guardrails

- A usage error never writes to standard output.
- A usage error never opens the database and never opens a network connection.
- Exit status `2` is reserved for usage errors; operational failure is `1` and a rejected file is `3`.
