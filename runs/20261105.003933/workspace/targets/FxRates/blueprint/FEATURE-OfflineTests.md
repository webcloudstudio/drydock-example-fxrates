---
drydock_blueprint_id: 080e2b6c-9dd0-48de-be8f-b2028b9a3cef
drydock_core_id: 080e2b6c-9dd0-48de-be8f-b2028b9a3cef
---
# FEATURE: Offline Test Suite

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | The application's own pytest suite runs through bin/test.sh offline and exits zero only when every test passes. |
| Depends On | FEATURE-CliHelp.md, FEATURE-FetchFailure.md, FEATURE-LoadUnreadable.md, FEATURE-LoadVisibility.md, FEATURE-Currencies.md, FEATURE-Stats.md, FEATURE-RequestValidation.md, FEATURE-RatesLatest.md, FEATURE-ConvertLatest.md, FEATURE-HistoryEmpty.md, FEATURE-HistoryUnknown.md |
| Consumes | bin/test.sh |

## Purpose

`bin/test.sh` is a POSIX-compatible script that runs the project's pytest suite from the application root and exits zero only when every test passes. This feature confirms that the suite covers the product and that it needs no network.

## Behavior

- The suite covers each command (`init`, `load`, `fetch`, `serve`), each load rule, each endpoint, the effective-date rule, rounding half to even, and each error status.
- Tests use real isolated databases. Each test initializes its store through the application init command or `persistence.initialize_database` before use, owns its records, and isolates its writes.
- `fetch` is tested only with a stubbed `fetch.download_archive`.
- An autouse fixture denies every non-loopback socket connection so the suite passes with network access denied.
- Tests never delete or replace the configured working application database.

## Database Interface

- None — persistence is owned by FEATURE-RateStorage.md and DATABASE.md.

## Programmatic Acceptance

=== AC offline-suite-passes ===
Intent: bin/test.sh run from the application root exits 0, which holds only when every test in the project's own pytest suite passes.
Requires: executable=sh; scope=test
Requires: python-package=pytest; scope=test

import subprocess
import sys

result = subprocess.run(
    ["sh", "bin/test.sh"],
    capture_output=True,
    text=True,
    timeout=900,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC offline-suite-passes ===

=== AC offline-suite-denied-network ===
Intent: With network access removed from the process by a user and network namespace, bin/test.sh still exits 0, so the suite needs no network; the check applies when the unshare executable is present.
Requires: executable=sh; scope=test
Requires: executable=unshare; scope=test

import shutil
import subprocess
import sys

if shutil.which("unshare") is None:
    print("unshare not available; network-denied run not attempted")
else:
    result = subprocess.run(
        ["unshare", "-rn", "sh", "bin/test.sh"],
        capture_output=True,
        text=True,
        timeout=900,
    )
    print(result.stdout)
    print(result.stderr, file=sys.stderr)
    assert result.returncode == 0
=== END AC offline-suite-denied-network ===

## User Acceptance

- None.

## Guardrails

- No test opens a network connection; `fetch` is exercised only through a stubbed download.
- Tests never delete or replace the configured working application database.
- `bin/test.sh` exits non-zero when any test fails.
