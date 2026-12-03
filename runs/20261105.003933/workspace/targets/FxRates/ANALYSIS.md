# Blueprint Analysis: drydock FxRates Uat Case

## Commander Expectations

- assert the product loads ECB euro reference rate history into a local SQLite store through a command line
- assert the product serves rates by date, currency conversion, and currency history as JSON over HTTP
- assert a request for a date uses the latest ECB publication on or before that date
- assert conversion and history results use exact decimal arithmetic rounded half to even
- assert the supplied grader `sources/run.sh` exits zero against the completed application

## Crew

| Crew | Charge |
|---|---|
| Commander | Defines intent and decides what done means. |
| Team Lead | Confirms epic completeness and stakeholder expectations. |
| Planning Crew | Authors atomic specifications and the ordered Manifest. |
| Shipyard Crew | Builds the tickets without synchronous Commander access. |

## Story List

### Feature: Database Initialization

| ID | Story | High-level AC |
|---|---|---|
| DB-001 | Initialize a new store with `fxrates init` | Init creates missing tables and indexes through `persistence.initialize_database(dsn)`, prints nothing, and exits 0. |
| DB-002 | Keep existing schema and rates on repeated init | A second init succeeds, and every stored rate is unchanged. |

### Feature: ECB History Loading

| ID | Story | High-level AC |
|---|---|---|
| LOAD-001 | Load a valid ECB history file | `fxrates load <csv>` prints `dates,rates` and the stored counts, then exits 0. |
| LOAD-002 | Store published rates exactly as text and skip N/A | Each non-N/A rate is stored as published text, and N/A values store nothing. |
| LOAD-003 | Replace rates already stored for the same date and currency | Reloading a file leaves the database unchanged, and changed values replace stored ones. |
| LOAD-004 | Reject an invalid file without writing any rate | A bad field count, date, repeated date, or value exits 3 and stores nothing. |
| LOAD-005 | Report an unreadable file as an operational failure | A missing or unreadable file exits 1 with nothing on standard output. |

### Feature: Fetch

| ID | Story | High-level AC |
|---|---|---|
| FETCH-001 | Download and load the ECB archive | `fxrates fetch` downloads the ECB zip, extracts `eurofxref-hist.csv`, and loads it as `load` does. |
| FETCH-002 | Report a failed download | A failed download exits 1 and stores nothing. |

### Feature: Command Line Usage

| ID | Story | High-level AC |
|---|---|---|
| CLI-001 | Refuse usage errors with exit code 2 | An unknown command, a wrong argument count, or a non-integer `--port` exits 2. |
| CLI-002 | Provide help text for each command | Every command and sub-verb has defined help text. |

### Feature: Service Health and Inventory

| ID | Story | High-level AC |
|---|---|---|
| SERVE-001 | Serve the HTTP API on a chosen local port | `fxrates serve --port <n>` listens on `127.0.0.1:<n>`, with port 8000 as the default. |
| SERVE-002 | Answer the health check | `GET /health` returns 200 with `{"status": "ok"}`. |
| SERVE-003 | Report store statistics | `GET /stats` returns counts and the first and last dates, with nulls when empty. |
| SERVE-004 | List stored currencies | `GET /currencies` returns every currency with a stored rate, ascending. |
| SERVE-005 | Show a completed load to the next request | A load finished while the server runs is visible to the next HTTP request. |

### Feature: Rates by Date

| ID | Story | High-level AC |
|---|---|---|
| RATES-001 | Return the rates for a date | `GET /rates/{date}` returns every rate on the effective date, with `requested` and `date` fields. |
| RATES-002 | Resolve a date to the latest publication on or before it | A date with no earlier publication returns 404. |
| RATES-003 | Return the latest rates | `GET /rates/latest` returns the latest publication with `"requested": "latest"`. |

### Feature: Currency Conversion

| ID | Story | High-level AC |
|---|---|---|
| CONVERT-001 | Convert an amount on a requested date | `GET /convert` returns the effective date, rate rounded to six decimals, and result rounded to two decimals. |
| CONVERT-002 | Convert on the latest publication when no date is given | Without `date`, the latest publication is used. |
| CONVERT-003 | Treat EUR as the base currency with implicit rate 1 | Conversions to and from EUR use the implicit rate of 1. |

### Feature: Currency History

| ID | Story | High-level AC |
|---|---|---|
| HIST-001 | Summarize a currency's history over a period | `GET /history/{code}` returns count, min, max, mean, and ascending points within the bounds. |
| HIST-002 | Return an empty history when no points match | With no points, count is 0, min, max, and mean are null, and points is empty. |
| HIST-003 | Refuse history for a currency with no stored rate | An unknown currency, including EUR, returns 404. |

### Feature: Request Validation

| ID | Story | High-level AC |
|---|---|---|
| VALID-001 | Refuse malformed requests with 422 | A malformed date or amount, or a missing required parameter, returns 422. |

### Feature: Quality Gates

| ID | Story | High-level AC |
|---|---|---|
| QUALITY-001 | Run the offline application test suite | `bin/test.sh` exits zero with network access denied when every test passes. |
| QUALITY-002 | Pass the supplied grader | `sh sources/run.sh` exits zero against the completed application. |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | CLI-002 | Every command and sub-verb shall have defined help text. |
| AC-002 | FETCH-002 | If a download fails, then `fetch` shall leave every stored rate unchanged and write nothing to standard output. |
| AC-003 | RATES-003 | If the store holds no rates, then `GET /rates/latest` shall respond 404. |
| AC-004 | CONVERT-002 | If the store holds no rates, then `GET /convert` without `date` shall respond 404. |
| AC-005 | LOAD-001 | When a file has a valid header and no data rows, the application shall load it with `dates,rates` reported as `0,0` and exit 0. |
| AC-006 | RATES-001 | If the path date is well formed but is not a real calendar date, such as `2025-02-30`, then the application shall respond 422. |
| AC-007 | HIST-002 | If `start` is after `end`, then `GET /history/{code}` shall respond 200 with count 0 and empty points. |
| AC-008 | CONVERT-001 | When `amount` is `0`, the application shall return result `"0.00"` with the same rate as the non-zero case. |
| AC-009 | SERVE-001 | If the selected store is missing or uninitialized, then `serve` shall exit 1, write one diagnostic line to standard error, and create no store. |
| AC-010 | CONVERT-003 | When `from` and `to` name the same currency, the application shall return rate `"1.000000"` and a result equal to the amount rounded to two decimals. |

## Source Inventory

| Path | Content kind | Disposition | Reason |
|---|---|---|---|
| `sources/INSTRUCTIONS.md` | markdown | analyzed | readable UTF-8 |
| `sources/eurofxref-hist_2025-01.csv` | text | analyzed | readable UTF-8 |
| `sources/eurofxref-hist_2025-02-03_04.csv` | text | analyzed | readable UTF-8 |
| `sources/eurofxref-hist_bad.csv` | text | analyzed | readable UTF-8 |
| `sources/run.sh` | code | analyzed | readable UTF-8 |

## Relationship Model

| Source or group | Relationship type | Related source or group | Evidence | Delivery implication |
|---|---|---|---|---|
| sources/INSTRUCTIONS.md | instruction-to-test | sources/run.sh | Checks A1–A5, U1–U4, H1–H21, L1–L5 trace to the brief's command, endpoint, and error tables | Story titles trace to grader check groups. |
| sources/run.sh | dependency | sources/eurofxref-hist_2025-01.csv | A2 and A3 expect `22,176`; H2–H20 expect 22 dates and 176 rates | This fixture must be staged beside the grader. |
| sources/run.sh | dependency | sources/eurofxref-hist_2025-02-03_04.csv | L1 expects `2,16`; L2–L5 expect 24 dates and 192 rates | This fixture must be staged beside the grader. |
| sources/run.sh | dependency | sources/eurofxref-hist_bad.csv | A4 expects exit 3 | This fixture must be staged; LOAD-004 depends on it. |
| sources/INSTRUCTIONS.md | dependency | Database section | Init must precede load, and load must precede serve | DB-001 precedes LOAD-001, which precedes all query stories. |
| sources/INSTRUCTIONS.md | dependency | ECB history file rules | The load rules feed both the CLI and the rates table | LOAD-002 through LOAD-004 precede RATES, CONVERT, and HIST. |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/INSTRUCTIONS.md | normative specification | context | prompt-only |
| sources/run.sh | conformance harness | context | stage |
| sources/eurofxref-hist_2025-01.csv | asset | context | stage |
| sources/eurofxref-hist_2025-02-03_04.csv | asset | context | stage |
| sources/eurofxref-hist_bad.csv | asset | context | stage |

## Planning Instructions

### Delivery Shape

The system is a Python command-line tool and FastAPI JSON service over one SQLite table, `rates`. ECB CSV files enter through `load` or `fetch`, are validated in full, and are then written in one transaction. The CLI and the HTTP API both read the same store. The product is an executable `fxrates` at the application root.

### Story Realization Map

- DB-001: capability; sources/INSTRUCTIONS.md (Database, Command line); related: generated persistence package, run.sh A1.
- DB-002: capability; sources/INSTRUCTIONS.md (Database); related: run.sh A1–A3.
- LOAD-001: capability; sources/INSTRUCTIONS.md (ECB history file rules 1–5); related: sources/eurofxref-hist_2025-01.csv, run.sh A2–A3.
- LOAD-002: capability; sources/INSTRUCTIONS.md (rule 2, Values); related: sources/eurofxref-hist_2025-01.csv (HRK N/A column).
- LOAD-003: capability; sources/INSTRUCTIONS.md (rule 4); related: run.sh A3.
- LOAD-004: capability; sources/INSTRUCTIONS.md (rule 3, Exit codes); related: sources/eurofxref-hist_bad.csv, run.sh A4.
- LOAD-005: capability; sources/INSTRUCTIONS.md (Exit codes); related: run.sh A5.
- FETCH-001: integration; sources/INSTRUCTIONS.md (fetch); related: stubbed download in tests only.
- FETCH-002: integration; sources/INSTRUCTIONS.md (fetch, Exit codes); related: stubbed download in tests only.
- CLI-001: capability; sources/INSTRUCTIONS.md (Exit codes); related: run.sh U1–U4.
- CLI-002: capability; sources/INSTRUCTIONS.md (Command line); related: AC-001.
- SERVE-001: capability; sources/INSTRUCTIONS.md (serve, Database startup); related: run.sh start_server.
- SERVE-002: capability; sources/INSTRUCTIONS.md (HTTP API); related: run.sh H1.
- SERVE-003: capability; sources/INSTRUCTIONS.md (HTTP API); related: run.sh H2.
- SERVE-004: capability; sources/INSTRUCTIONS.md (HTTP API); related: run.sh H3.
- SERVE-005: capability; sources/INSTRUCTIONS.md (HTTP API, final sentence); related: run.sh L1–L2.
- RATES-001: capability; sources/INSTRUCTIONS.md (HTTP API, Values); related: run.sh H4, H6, H7.
- RATES-002: capability; sources/INSTRUCTIONS.md (Effective date); related: run.sh H5, H6.
- RATES-003: capability; sources/INSTRUCTIONS.md (HTTP API); related: run.sh H8, L3.
- CONVERT-001: capability; sources/INSTRUCTIONS.md (Values, Errors); related: run.sh H9, H10, H12, H13–H16.
- CONVERT-002: capability; sources/INSTRUCTIONS.md (`/convert` without date); related: run.sh H11.
- CONVERT-003: capability; sources/INSTRUCTIONS.md (EUR is the base); related: run.sh H11.
- HIST-001: capability; sources/INSTRUCTIONS.md (`/history` contract); related: run.sh H17, H18, L5.
- HIST-002: capability; sources/INSTRUCTIONS.md (`/history` empty case); related: run.sh H20.
- HIST-003: capability; sources/INSTRUCTIONS.md (Errors); related: run.sh H19.
- VALID-001: capability; sources/INSTRUCTIONS.md (Errors, 422); related: run.sh H7, H14, H15, H21.
- QUALITY-001: test harness; sources/INSTRUCTIONS.md (Tests); related: st-002, st-009.
- QUALITY-002: acceptance contract; sources/run.sh; related: st-001, all implementation stories.

### Test and Acceptance Strategy

Feature stories verify through focused pytest modules that use `TestClient` and isolated, initialized temporary stores. Those stories declare `Suite: scoped` and never execute `sources/run.sh`, because the grader accepts no scope selector.

QUALITY-002 is the single terminal verification story. It depends on every implementation story and declares `Suite: full`. It runs the unfiltered `sh sources/run.sh`, and its assertion is that every supplied check passes and the grader exits zero. This proves st-001.

QUALITY-001 runs `bin/test.sh` under network denial and proves st-002 and st-009.

### Sequencing and Dependencies

- DB-001 precedes DB-002, LOAD-001, and every query story, because the grader runs init before any load or server command.
- LOAD-001 through LOAD-005 precede SERVE-002 onward. The January fixture must load before RATES, CONVERT, and HIST are verified.
- SERVE-005 follows SERVE-001 and LOAD-001.
- FETCH-001 and FETCH-002 depend on LOAD-001 and LOAD-004, and are verified only with a stubbed download.
- QUALITY-002 is last. It depends on all implementation stories.

### Source Conflicts and Gaps

- No cross-source definitions conflict. The brief, the grader, and the prior SEA_TRIALS contract agree on the stack, the endpoints, the status codes, and the exit codes.
- Sources do not state the behavior for an empty store on `/rates/latest` or `/convert` without date, a header-only file, `start` after `end`, a same-currency conversion, a calendar-invalid path date, or serve against a missing store. These are resolved by AC-003 through AC-010, using the narrowest behavior consistent with the sources.
- Sources do not state a download timeout. Failure behavior is stated (exit 1). No numeric timeout is invented, and the download is stubbed in tests.
- The technology stack declares SQLAlchemy and Alembic rows under the relational-persistence rule. The sources instead mandate the generated persistence package with a DATABASE-owned `schema.sql` and no migrations. TECHNOLOGY_STACK.md records both and notes the conflict. The Commander should confirm or strike the SQLAlchemy and Alembic rows before planning.

## Analysis Notes
generated: 2026-11-04
blueprint: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/workspace/targets/FxRates/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 10
  stories: 28
  stack: Python 3.11+, FastAPI, uvicorn, SQLite, pytest
  display_name: not proposed
  short_description: not proposed

Observations: Identity fields are already set, so no identity questionnaire is emitted. The story count is below the 80-story sanity threshold. The stack gate note in Source Conflicts and Gaps is the only open item, and it does not block analysis.
