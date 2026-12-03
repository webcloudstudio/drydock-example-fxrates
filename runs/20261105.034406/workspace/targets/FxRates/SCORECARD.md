# Scorecard: FxRates

## Specification

> **NOT YET RUN**
> drydock score spec FxRates

## Acceptance

> **PASSED**
> drydock score ac FxRates · 2026-11-05T04:34:57.009+00:00

PASS 32   FAIL 0   UNVERIFIED 0   PREPASSED 0   (32 AC total)

## Build

> **RECORDED**
> drydock score build FxRates

Blocks: 6   Repaired: 1   Failed: 0
Tokens: 2,496,699 (cached 2,169,600, output 25,308)   Cache hit rate: 87.8%

## Release

> **RELEASED**
> drydock score release FxRates · 2026-11-05T04:36:24.407+00:00

- Verdict: PASSED

FxRates: PASSED — 10 of 10

  st-001  MET       ["sh", "sources/run.sh"] exited 0; sources/run.sh: command exited 0; governed gate: PASS, 35 passed
  st-002  MET       bin/test.sh; probe: sh bin/test.sh exited 0; 42 passed
  st-003  MET       services/ecb_loader.py: rows are validated before open_database and upsert; persistence/schema.py: rates upsert accepts and returns rate as str; sources/run.sh: A2, A3, and A4 passed
  st-004  MET       app_server/main.py: /health returns {"status": "ok"}; sources/run.sh: H1 GET /health passed
  st-005  MET       app_server/main.py: _effective selects max date <= requested or raises 404; sources/run.sh: H4, H5, and H6 passed
  st-006  MET       app_server/main.py: Decimal calculations use ROUND_HALF_EVEN; sources/run.sh: H9-H12 and H17-H21 passed
  st-007  MET       app_server/main.py: malformed dates and amounts raise 422; absent currency rates raise 404; sources/run.sh: H7 and H13-H16 passed
  st-008  MET       app_server/main.py: database access uses persistence.open_database; services/ecb_loader.py: database_dsn selects DATABASE_URL and calls persistence.open_database; persistence/schema.py: rates operations use str rate values; persistence/db.py: open_database selects the driver from the DSN
  st-009  MET       ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; unshare -rn sh bin/test.sh: pinned exit code 0; governed observation: 42 passed
  st-010  MET       tests/test_fetch_load_commands.py: test_fetch_command_extracts_and_loads_stubbed_archive; tests/test_fetch_load_commands.py: test_fetch_download_failure_returns_operational_error; offline test run: 42 passed

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The completed fxrates shall make sh sources/run.sh exit zero; that script's exit status is the sole acceptance verdict. | MET | ["sh", "sources/run.sh"] exited 0; sources/run.sh: command exited 0; governed gate: PASS, 35 passed |
| st-002 | technical | The application shall provide a POSIX-compatible bin/test.sh that exits zero when every automated test passes. | MET | bin/test.sh; probe: sh bin/test.sh exited 0; 42 passed |
| st-003 | behavioral | When an ECB history file is loaded, the application shall store every non-N/A rate as published text, replace rates already stored for the same date and currency, and, if any row is invalid, exit 3 and store nothing. | MET | services/ecb_loader.py: rows are validated before open_database and upsert; persistence/schema.py: rates upsert accepts and returns rate as str; sources/run.sh: A2, A3, and A4 passed |
| st-004 | technical | When fxrates serve --port is run, the application shall answer GET /health on 127.0.0.1 at that port with status 200 and {"status": "ok"}. | MET | app_server/main.py: /health returns {"status": "ok"}; sources/run.sh: H1 GET /health passed |
| st-005 | behavioral | When rates or a conversion are requested for a date, the application shall use the latest publication date on or before it, and respond 404 when there is none. | MET | app_server/main.py: _effective selects max date <= requested or raises 404; sources/run.sh: H4, H5, and H6 passed |
| st-006 | behavioral | The application shall compute /convert rates and results and /history statistics with exact decimal arithmetic rounded half to even, matching the known answers in sources/run.sh. | MET | app_server/main.py: Decimal calculations use ROUND_HALF_EVEN; sources/run.sh: H9-H12 and H17-H21 passed |
| st-007 | behavioral | If a request has a malformed date or amount or lacks a required parameter, then the application shall respond 422; if it names an unknown currency, then it shall respond 404. | MET | app_server/main.py: malformed dates and amounts raise 422; absent currency rates raise 404; sources/run.sh: H7 and H13-H16 passed |
| st-008 | technical | The application shall reach the database only through the shipped persistence library, selected by DATABASE_URL, with rates stored as text and never as floating point. | MET | app_server/main.py: database access uses persistence.open_database; services/ecb_loader.py: database_dsn selects DATABASE_URL and calls persistence.open_database; persistence/schema.py: rates operations use str rate values; persistence/db.py: open_database selects the driver from the DSN |
| st-009 | technical | The application's bin/test.sh shall exit zero when run with network access denied. | MET | ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; unshare -rn sh bin/test.sh: pinned exit code 0; governed observation: 42 passed |
| st-010 | technical | The application's automated tests shall run fetch against a stubbed download, covering a successful load and a failed download that exits 1. | MET | tests/test_fetch_load_commands.py: test_fetch_command_extracts_and_loads_stubbed_archive; tests/test_fetch_load_commands.py: test_fetch_download_failure_returns_operational_error; offline test run: 42 passed |

**Material decisions:**

- Organize the service as separate application, CLI, and persistence packages — 
