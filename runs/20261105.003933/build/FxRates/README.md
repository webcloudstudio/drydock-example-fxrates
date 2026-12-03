# drydock FxRates Uat Case

Drydock uat - FxRates is the web-service kit and the first to exercise FastAPI. The source is an original brief for a currency rates service: a command line loads the European Central Bank euro reference rate history into SQLite, and a FastAPI JSON API serves rates by date (resolved to the latest publication on or before it), conversions between any two currencies with exact decimal rounding, and a currency's history. The supplied grader, sources/run.sh, loads real ECB files for January 2025 plus two February dates, starts the server on a free local port, and makes 35 checks of command output and HTTP status and JSON body. Run with drydock uat FxRates. Source Repo: none, the brief is original to this kit; data from the ECB euro foreign exchange reference rates.

## Intent

Build a currency rates service, an executable named `fxrates` at the application root, as
described in `sources/INSTRUCTIONS.md`. A command line loads the ECB euro reference rate history
into SQLite, and a FastAPI JSON API serves the rates on a date, conversions between any two
currencies, and a currency's history with minimum, maximum, and mean.

Correctness is measured by `sources/run.sh`: it loads the supplied ECB files, starts the server on
a free local port, and makes 35 checks of command output and HTTP status and JSON body. The goal is
every check passing.

## What It Does

Provide the executable at the application root and the dispatcher that later command stories extend.
This story registers no concrete command.

A user can discover the command line from the executable itself. `fxrates --help` and `fxrates <command> --help` for `init`, `load`, `fetch` and `serve` each print non-empty help text on standard output and exit 0.

Usage errors are a distinct class of failure with their own exit status, `2`, separate from operational failure (`1`) and a rejected file (`3`). This feature verifies that every registered command follows the convention and fixes any command that does not.

Answer "how much of currency B is this amount of currency A" using the ECB rates on the effective date, with exact decimal arithmetic.

When `GET /convert` is called without `date`, the conversion uses the latest publication date stored. The response `date` field carries that date. The rate, the result, the rounding and the error statuses are those of `FEATURE-Convert.md`.

`GET /currencies` tells a caller which currencies the store can answer for.

Turn the text of an ECB history file into the rate entries to store, or reject the whole file. The
parser is a pure function with no database access.

The ECB publishes on working days only. A request for date `D` uses the latest stored publication date on or before `D`. This feature provides the one function every date-based route and the conversion logic share, so the rule exists in one place.

Every stored rate is units of a currency per euro, and EUR itself has the implicit rate 1. The conversion route needs the exact ratio between any two currencies on the effective date. This feature owns that arithmetic so rounding happens only at the output boundary.

`fxrates_app/fetch.py` defines `download_archive() -> bytes`, the only code that touches the network. It fetches `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip` with standard-library `urllib` and a finite 60 second timeout. The `fetch` command calls it through the module attribute (`fetch.download_archive()`), so tests can replace it. It then reads `eurofxref-hist.csv` from the archive in memory with `zipfile`, decodes it, and passes the text to the shared pipeline `fxrates_app.loading.load_csv_text`. Stdout and exit statuses match `load`: `dates,rates` then `<dates>,<rates>` and exit 0; a rejected CSV exits 3. The command takes no arguments, so extra arguments are a usage error (exit 2).

If `fetch.download_archive` raises any exception, or the bytes are not a valid zip archive, or the archive lacks `eurofxref-hist.csv`, or the member cannot be decoded, `fxrates fetch` exits 1, prints nothing to stdout, and writes one diagnostic line to stderr. No write happens in these cases. An archive whose CSV is invalid is a rejected file and exits 3, as `load` does, with nothing stored.

`GET /health` tells a caller that the service is up. The harness polls it to learn when `fxrates serve` is ready.

`GET /history/{code}[?start=<date>][&end=<date>]` returns the stored rates of one currency for the publication dates from `start` through `end` inclusive, ascending, with count, minimum, maximum and mean.

When a currency has stored rates but none fall within the requested period, `GET /history/{code}` responds 200 with `count` 0, `min`, `max` and `mean` null, and `points` an empty list. This includes a `start` that is after `end`.

A `GET /history/{code}` for a currency with no stored rate at all responds 404. This includes `EUR`, which has an implicit rate but no stored rows, and a currency such as `HRK` whose published values were all `N/A` so nothing was stored.

Initialize the selected store so later commands and the server can use it.

`fxrates load <csv>` reads an ECB history file, validates the whole file, and stores it in one pass. The shared pipeline is `fxrates_app/loading.py: load_csv_text(text) -> (dates, rates)`. It opens the store with `open_database(database_dsn())`, calls `ecb.parse_history`, then `rates.store_history`, and closes the database. It raises `RejectedFile` for an invalid file. `fxrates fetch` reuses it. The command registers itself in the CLI registry from `cli-entry`.

When `fxrates load` cannot read its file, the failure is operational (exit 1), not a validation rejection (exit 3). Any `OSError` raised while opening or reading the path, and any `UnicodeDecodeError` while decoding it, exits 1. Stdout stays empty, one diagnostic line goes to stderr, and nothing is stored. The read happens before any database open or write.

The service reads the store afresh on each request, so rates loaded with `fxrates load` while `fxrates serve` is running appear without a restart.

`bin/test.sh` is a POSIX-compatible script that runs the project's pytest suite from the application root and exits zero only when every test passes. This feature confirms that the suite covers the product and that it needs no network.

`rates.store_history(db, entries)` is the only write path from parsed ECB data into the `rates` table. It lives in `fxrates_app/rates.py`. It runs only after `ecb.parse_history` has validated the whole file, so it never sees a partial or rejected file.

Serve the euro reference rates published on a date. A request for a date the ECB did not publish on, such as a weekend, answers with the latest earlier publication.

Serve the most recent ECB publication without the caller knowing its date.

This integration story proves that every route uses the shared validators in `app_server.validation` and that validation and not-found conditions are kept distinct across the API.

`fxrates serve [--port <n>]` starts the JSON API. The supplied grader starts it on a free port and waits for `GET /health`.

`GET /stats` summarizes the store so a caller can see how many dates and rates are held and the range they cover.

Stand up the FastAPI application that later stories add endpoints to, and the shared validators that
produce status 422 for malformed requests. This story adds no endpoint.

## Stack

Python

## Setup and Running

**Before first run:**

- Copy `.env.example` to `.env` and fill in local values before starting.
- Confirm the repository has the expected remote with `git remote -v`; add `origin` if the startup guard requires it.
- Run `git status --short` and commit or intentionally stash local changes before deployment-oriented runs.

**Install dependencies:**

```bash
uv sync
```

## Verification

```bash
bash bin/test.sh
```

## Next Steps

- Complete the first-run checks above.
- Run `bash bin/test.sh` before making release or deployment changes.
