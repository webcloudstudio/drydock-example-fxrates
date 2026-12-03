---
drydock_blueprint_id: 8c7828b9-a358-4258-adac-1ab6f0f76e0e
drydock_core_id: 8c7828b9-a358-4258-adac-1ab6f0f76e0e
---
# FEATURE: CLI Entry

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | The fxrates executable, the CLI dispatcher with a command registry, and the exit-code convention. |
| Depends On | ARCHITECTURE.md, DATABASE.md |
| Provides | fxrates, cli.main |
| Consumes | fxrates_app.config.database_dsn |

## Purpose

Provide the executable at the application root and the dispatcher that later command stories extend.
This story registers no concrete command.

## Interface

- `fxrates`: an executable file at the application root. It activates `.venv` and calls
  `cli.main(sys.argv[1:])`, using the return value as the exit status.
- `cli/__init__.py`: `main(argv: list[str] | None = None) -> int`.
- `cli/testing.py`: `cli_runner(*args) -> (exit_code, stdout, stderr)`, as the foundation contract
  states.
- `cli/registry.py`: `register(name: str, handler: Callable[[list[str]], int], help: str) -> None`.
  The handler receives the argument list after the command name and returns the exit code. `main`
  returns that value.
- Exit codes: `0` success, `1` operational failure, `2` usage error, `3` rejected file.
- A missing command, an unknown command, and any argparse error return `2`, with nothing on standard
  output and diagnostics on standard error.

## Programmatic Acceptance

=== AC dispatch-usage-errors ===
Intent: With no command or an unregistered command, main returns the usage exit code 2 and writes nothing to standard output.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner()
assert code == 2
assert out == ""

code, out, err = cli_runner("zz-unregistered-command")
assert code == 2
assert out == ""
=== END AC dispatch-usage-errors ===

=== AC registry-dispatch ===
Intent: A registered handler receives the arguments after the command name, and main returns the handler's exit code unchanged.
Requires: executable=python3; scope=test

from cli.registry import register
from cli.testing import cli_runner

seen = []

def failing(args):
    seen.append(list(args))
    return 3

def passing(args):
    seen.append(list(args))
    return 0

register("zz-probe-fail", failing, "probe command that fails")
register("zz-probe-pass", passing, "probe command that passes")

args = ["alpha", "beta"]
code, out, err = cli_runner("zz-probe-fail", *args)
assert code == 3
assert seen == [args]

code, out, err = cli_runner("zz-probe-pass")
assert code == 0
assert seen == [args, []]
=== END AC registry-dispatch ===

=== AC executable-exit-status ===
Intent: The fxrates executable exists at the application root, is executable, and exits with 2 and empty standard output for no command and for an unknown command.
Requires: executable=python3; scope=test

import os
import subprocess
import sys

assert os.path.isfile("fxrates")
assert os.access("fxrates", os.X_OK)

for argv in (["./fxrates"], ["./fxrates", "zz-unknown-command"]):
    result = subprocess.run(argv, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    print(result.stdout)
    print(result.stderr, file=sys.stderr)
    assert result.returncode == 2
    assert result.stdout == ""
=== END AC executable-exit-status ===

## User Acceptance

- None.

## Guardrails

- Register no concrete command in this story.
- Diagnostics go to standard error and never to standard output.
- Do not open a database driver directly.
