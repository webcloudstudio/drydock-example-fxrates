# Scorecard: FxRates

## Specification

> **NOT YET RUN**
> drydock score spec FxRates

## Acceptance

> **PASSED**
> drydock score ac FxRates · 2026-11-05T03:29:11.682+00:00

PASS 107   FAIL 0   UNVERIFIED 0   PREPASSED 0   (107 AC total)

## Build

> **RECORDED**
> drydock score build FxRates

Blocks: 15   Repaired: 1   Failed: 0
Tokens: 9,117,992 (cached 8,907,968, output 209,662)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release FxRates · 2026-11-05T03:31:42.927+00:00

- Verdict: PASSED

FxRates: PASSED — 10 of 10

  st-001  MET       ["sh", "sources/run.sh"] exited 0; governed_gate full: PASS, return_code 0, 'FxRates: 35 passed, 0 failed (of 35)'; sources/run.sh:1-20 is the grader whose exit status is the acceptance verdict
  st-002  MET       observation st-009: bin/test.sh exited 0, '304 passed, 1 skipped in 12.96s'; bin/test.sh:24-33 runs `python -m pytest -q` in .venv and exits with its status; bin/test.sh is POSIX sh (#!/bin/sh, set -eu, no bashisms)
  st-003  MET       grader judgement
  st-004  MET       governed_gate PASS H1: GET /health; governed_gate PASS S-start: serve --port answered /health (run.sh start_server)
  st-005  MET       governed_gate PASS H5: /rates/2025-01-18 returned date 2025-01-17; governed_gate PASS H6: /rates/2024-12-31 returned 404; governed_gate PASS H16: /convert with date 2024-12-01 returned 404; fxrates_app/effective.py resolves the effective date
  st-006  MET       governed_gate PASS H9-H12: exact rate/result strings matched, e.g. 40482.94 for EUR->JPY 250.25; governed_gate PASS H17, H18, H20: history min/max/mean matched; fxrates_app/convert.py:31-34 quantize with ROUND_HALF_EVEN to 6 and 2 decimals; fxrates_app/summary.py:77 mean quantized with ROUND_HALF_EVEN
  st-007  MET       governed_gate PASS H7: /rates/2025-13-01 returned 422; governed_gate PASS H14: missing amount returned 422; governed_gate PASS H15: amount=abc returned 422; governed_gate PASS H21: malformed start date returned 422; governed_gate PASS H13 and H19: unknown currencies XXX and HRK returned 404
  st-008  MET       grader judgement
  st-009  MET       ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; observation st-009: `unshare -rn sh bin/test.sh` exited 0, '304 passed, 1 skipped'
  st-010  MET       grader judgement

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The completed fxrates shall make sh sources/run.sh exit zero; that script's exit status is the sole acceptance verdict. | MET | ["sh", "sources/run.sh"] exited 0; governed_gate full: PASS, return_code 0, 'FxRates: 35 passed, 0 failed (of 35)'; sources/run.sh:1-20 is the grader whose exit status is the acceptance verdict |
| st-002 | technical | The application shall provide a POSIX-compatible bin/test.sh that exits zero when every automated test passes. | MET | observation st-009: bin/test.sh exited 0, '304 passed, 1 skipped in 12.96s'; bin/test.sh:24-33 runs `python -m pytest -q` in .venv and exits with its status; bin/test.sh is POSIX sh (#!/bin/sh, set -eu, no bashisms) |
| st-003 | behavioral | When an ECB history file is loaded, the application shall store every non-N/A rate as published text, replace rates already stored for the same date and currency, and, if any row is invalid, exit 3 and store nothing. | MET | grader judgement |
| st-004 | technical | When fxrates serve --port is run, the application shall answer GET /health on 127.0.0.1 at that port with status 200 and {"status": "ok"}. | MET | governed_gate PASS H1: GET /health; governed_gate PASS S-start: serve --port answered /health (run.sh start_server) |
| st-005 | behavioral | When rates or a conversion are requested for a date, the application shall use the latest publication date on or before it, and respond 404 when there is none. | MET | governed_gate PASS H5: /rates/2025-01-18 returned date 2025-01-17; governed_gate PASS H6: /rates/2024-12-31 returned 404; governed_gate PASS H16: /convert with date 2024-12-01 returned 404; fxrates_app/effective.py resolves the effective date |
| st-006 | behavioral | The application shall compute /convert rates and results and /history statistics with exact decimal arithmetic rounded half to even, matching the known answers in sources/run.sh. | MET | governed_gate PASS H9-H12: exact rate/result strings matched, e.g. 40482.94 for EUR->JPY 250.25; governed_gate PASS H17, H18, H20: history min/max/mean matched; fxrates_app/convert.py:31-34 quantize with ROUND_HALF_EVEN to 6 and 2 decimals; fxrates_app/summary.py:77 mean quantized with ROUND_HALF_EVEN |
| st-007 | behavioral | If a request has a malformed date or amount or lacks a required parameter, then the application shall respond 422; if it names an unknown currency, then it shall respond 404. | MET | governed_gate PASS H7: /rates/2025-13-01 returned 422; governed_gate PASS H14: missing amount returned 422; governed_gate PASS H15: amount=abc returned 422; governed_gate PASS H21: malformed start date returned 422; governed_gate PASS H13 and H19: unknown currencies XXX and HRK returned 404 |
| st-008 | technical | The application shall reach the database only through the shipped persistence library, selected by DATABASE_URL, with rates stored as text and never as floating point. | MET | grader judgement |
| st-009 | technical | The application's bin/test.sh shall exit zero when run with network access denied. | MET | ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; observation st-009: `unshare -rn sh bin/test.sh` exited 0, '304 passed, 1 skipped' |
| st-010 | technical | The application's automated tests shall run fetch against a stubbed download, covering a successful load and a failed download that exits 1. | MET | grader judgement |

**Ranked improvements:**
1. st-002 and st-003 have an empty `command`, so they rely on inference. Attach `command: ["sh", "bin/test.sh"]` to st-002 so the gate pins it.
2. Add an explicit tie-rounding case to the grader (for example, a conversion whose result ends exactly in 5 at the third decimal). The known answers do not exercise half-to-even ties, so st-006's rounding rule is currently only verified by reading the code.
3. Give st-003's atomicity and replacement clauses their own grader checks (exit 3 with zero rows changed, and a same-key overwrite), as the probe above did by hand.
