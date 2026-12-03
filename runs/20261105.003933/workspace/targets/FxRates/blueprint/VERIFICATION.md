---
drydock_blueprint_id: 04cde744-da51-4fca-9d68-0fbc72518e6e
drydock_core_id: 04cde744-da51-4fca-9d68-0fbc72518e6e
---
# FEATURE: Verification

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Terminal release gate that runs the supplied grader against the completed application. |
| Depends On | FEATURE-OfflineTests.md |

## Purpose

This is the terminal story. Every other story precedes it. It runs the unfiltered supplied grader, `sh sources/run.sh`, from the application root and requires exit 0. The grader initializes a fresh temporary store, loads the supplied ECB files, starts `./fxrates serve` on a free local port, and makes 35 checks of command output and HTTP status and JSON body.

## Behavior

- The grader's exit status is the whole verdict.
- A failure is fixed in the owning application code. The grader, its data files, and everything under `sources/` are never modified, regenerated, or substituted.
- Application code never reads `sources/run.sh` or any supplied data file.

## Database Interface

- None — persistence is owned by DATABASE.md and the feature stories that cite it.

## Programmatic Acceptance

=== AC grader-passes ===
Intent: The completed application makes the supplied grader sources/run.sh exit 0, meaning all of its checks pass.
Suite: full
Requires: executable=sh; scope=test
Requires: executable=python3; scope=test

import subprocess
import sys

result = subprocess.run(
    ["sh", "sources/run.sh"],
    capture_output=True,
    text=True,
    timeout=900,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC grader-passes ===

## User Acceptance

- None.

## Guardrails

- Do not modify, rewrite, regenerate, or substitute any file under `sources/`.
- Do not read `sources/run.sh` or any supplied data file from application code.
- Do not hardcode a rate, a date, a count, or a computed value; every value comes from a query.
