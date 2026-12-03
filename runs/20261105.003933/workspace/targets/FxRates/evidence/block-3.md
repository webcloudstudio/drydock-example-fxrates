# Evidence: Block 3 · Foundational (block-3)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 15793
- execution id: 20261105.011307.604Z-d91bf473

## Stories built
- Provide the FastAPI application factory, database dependency, and shared request validators. (web-server) [story]
- Provide the fxrates executable and the CLI dispatcher with its exit-code convention. (cli-entry) [story]

## Acceptance tooling authorization
- FEATURE-CliEntry.md#d0077f30-95af-5fdb-bbd0-fb85288c7079: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliEntry.md#98b86671-aec1-549c-ab2f-48d9e0257f97: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliEntry.md#596b2f0d-a8a2-508c-a753-9db9a457b97e: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#033353a2-0c15-5dc4-9ad1-73e34eef6dc8: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#033353a2-0c15-5dc4-9ad1-73e34eef6dc8: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#36e5479f-8da5-56d9-95ea-8503ebf5f45c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#36e5479f-8da5-56d9-95ea-8503ebf5f45c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#b601b8c6-3448-5a89-8ece-83402ad673e5: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#b601b8c6-3448-5a89-8ece-83402ad673e5: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#950d534d-431d-5b64-bcd7-e93a102fe70b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-WebServer.md#950d534d-431d-5b64-bcd7-e93a102fe70b: python-package=httpx2; scope=test; authorization=existing Target environment

## Reusable compacts
- DATABASE_compact.md

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-WebServer.md (SP 2249)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE.md (SP 3615)
- stack: common_compact.md (SP 1653)
- stack: fastapi.md (SP 1022)
- implements: FEATURE-CliEntry.md (SP 1345)
- stack: cli.md (SP 2689)

## Build directory changes
- app_server/__init__.py
- app_server/dependencies.py
- app_server/main.py
- app_server/testing.py
- app_server/validation.py
- cli/__init__.py
- cli/__main__.py
- cli/commands.py
- cli/errors.py
- cli/parser.py
- cli/registry.py
- cli/testing.py
- data/logs/test_2026-11-04_201356.log
- data/logs/test_2026-11-04_201516.log
- data/logs/test_2026-11-04_201544.log
- fxrates
- tests/test_app_factory.py
- tests/test_cli_dispatch.py
- tests/test_database_dependency.py
- tests/test_fxrates_executable.py
- tests/test_validation.py

## Pre-build acceptance observation
- RED: d0077f30-95af-5fdb-bbd0-fb85288c7079 (FEATURE-CliEntry.md)
  intent: With no command or an unregistered command, main returns the usage exit code 2 and writes nothing to standard output.
  error: foundation not built: `cli` is the package the cli foundation (cli.md) builds, and the build directory has no `cli/`. The criterion exercises the built application, so it was not run.
- RED: 98b86671-aec1-549c-ab2f-48d9e0257f97 (FEATURE-CliEntry.md)
  intent: A registered handler receives the arguments after the command name, and main returns the handler's exit code unchanged.
  error: foundation not built: `cli` is the package the cli foundation (cli.md) builds, and the build directory has no `cli/`. The criterion exercises the built application, so it was not run.
- RED: 596b2f0d-a8a2-508c-a753-9db9a457b97e (FEATURE-CliEntry.md)
  intent: The fxrates executable exists at the application root, is executable, and exits with 2 and empty standard output for no command and for an unknown command.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "596b2f0d-a8a2-508c-a753-9db9a457b97e.py", line 5, in <module>
        assert os.path.isfile("fxrates")
               ^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 033353a2-0c15-5dc4-9ad1-73e34eef6dc8 (FEATURE-WebServer.md)
  intent: create_app returns a fresh FastAPI application on each call, the module-level app is a FastAPI instance, and web_client returns a TestClient. No endpoint is invoked, because endpoints belong to later stories.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: 36e5479f-8da5-56d9-95ea-8503ebf5f45c (FEATURE-WebServer.md)
  intent: IsoDate accepts real calendar dates, including a leap day, and refuses impossible or malformed dates with 422, as a path parameter. Fixtures are bound once and used on both sides.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: b601b8c6-3448-5a89-8ece-83402ad673e5 (FEATURE-WebServer.md)
  intent: Amount accepts digits with an optional fractional part and echoes the string as given; it refuses malformed values and a missing required parameter with 422.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: 950d534d-431d-5b64-bcd7-e93a102fe70b (FEATURE-WebServer.md)
  intent: OptionalIsoDate may be omitted, passes a valid date through unchanged, and refuses a malformed value with 422 as a query parameter.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: d0077f30-95af-5fdb-bbd0-fb85288c7079 (FEATURE-CliEntry.md)
  intent: With no command or an unregistered command, main returns the usage exit code 2 and writes nothing to standard output.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 98b86671-aec1-549c-ab2f-48d9e0257f97 (FEATURE-CliEntry.md)
  intent: A registered handler receives the arguments after the command name, and main returns the handler's exit code unchanged.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 596b2f0d-a8a2-508c-a753-9db9a457b97e (FEATURE-CliEntry.md)
  intent: The fxrates executable exists at the application root, is executable, and exits with 2 and empty standard output for no command and for an unknown command.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stderr:
    usage: fxrates [-h] command ...
    fxrates: error: the following arguments are required: command
    
    usage: fxrates [-h] command ...
    fxrates: error: argument command: invalid choice: 'zz-unknown-command' (choose from )
- PASS: 033353a2-0c15-5dc4-9ad1-73e34eef6dc8 (FEATURE-WebServer.md)
  intent: create_app returns a fresh FastAPI application on each call, the module-level app is a FastAPI instance, and web_client returns a TestClient. No endpoint is invoked, because endpoints belong to later stories.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 36e5479f-8da5-56d9-95ea-8503ebf5f45c (FEATURE-WebServer.md)
  intent: IsoDate accepts real calendar dates, including a leap day, and refuses impossible or malformed dates with 422, as a path parameter. Fixtures are bound once and used on both sides.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b601b8c6-3448-5a89-8ece-83402ad673e5 (FEATURE-WebServer.md)
  intent: Amount accepts digits with an optional fractional part and echoes the string as given; it refuses malformed values and a missing required parameter with 422.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 950d534d-431d-5b64-bcd7-e93a102fe70b (FEATURE-WebServer.md)
  intent: OptionalIsoDate may be omitted, passes a valid date through unchanged, and refuses a malformed value with 422 as a query parameter.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory to see what already exists.The config and persistence layers from earlier blocks exist. Next I'll read the persistence entry points, the existing tests, and the venv state.Earlier blocks are in place, and the venv has fastapi 0.162, uvicorn, httpx2, and pytest. Before writing code I need `open_database`'s behavior and a baseline test run.The baseline is green (8 passed). I'll check how `open_database` treats a missing file, since the web dependency depends on it.`open_database` creates the file's parent directory on demand and does not initialize schema, so the per-request dependency can open and close safely. I'll write the web-server side first.Now the CLI package. Parsing, registry, and dispatch are separate modules, and `main` returns exit codes instead of exiting, as the foundation requires.Next, the `fxrates` executable at the root. It activates `.venv` and hands off to the package, then I'll make it executable.The exit codes are right, but the usage error message is never printed: `main` swallows `UsageError` without writing its text. I'll fix that so diagnostics reach stderr.Two things to tighten before running: one route-check test is convoluted, and the dependency has no test yet. I'll simplify the first and add an isolated-store test for the per-request dependency.Last test file: one subprocess test for the packaging contract (the executable exists, is executable, and exits 2 with empty stdout), since the CLI guidance allows a single subprocess test for that. Then I'll run the suite.Two failures, both from argparse: the top-level parser classifies `--json`, `-x`, and `-h` as its own options before the subcommand's REMAINDER can take them. I'll route a registered command name straight to its handler with the raw remainder, and keep argparse for help, unknown commands, and missing commands. That keeps the usage errors on argparse.The suite is green: 67 passed, run through `sh bin/test.sh`, which exits 0. The executable now prints its usage error reasons to stderr and exits 2.

Restart required — run the start script or equivalent. This block adds the web-server package and the CLI entry point, which are server-side Python changes.

<reusable-compact filename="DATABASE.md">
Store: `persistence.open_database(dsn) -> Database`; `persistence.initialize_database(dsn) -> Database` (creates missing tables, preserves data). Operations: `db.rates.replace_rate(date, currency, rate) -> row(id,date,currency,rate)` (upsert on date+currency); `db.rates.list_all() -> rows` (date asc, currency asc); `db.rates.list_by_date(date) -> rows` (currency asc); `db.rates.list_by_currency(currency, start_date=None, end_date=None) -> rows` (inclusive bounds, date asc). Rates are stored as ECB text, never floats. Table `rates(id PK, date TEXT, currency TEXT, rate TEXT)`, UNIQUE(date,currency), INDEX(currency,date). Config: `fxrates_app.config.database_dsn()` (DATABASE_URL, then DATABASE_PATH, then data/app.db).
</reusable-compact>

RESULT: SUCCESS

FILES CHANGED:
- app_server/__init__.py
- app_server/main.py
- app_server/dependencies.py
- app_server/validation.py
- app_server/testing.py
- cli/__init__.py
- cli/__main__.py
- cli/commands.py
- cli/errors.py
- cli/parser.py
- cli/registry.py
- cli/testing.py
- fxrates
- tests/test_app_factory.py
- tests/test_validation.py
- tests/test_database_dependency.py
- tests/test_cli_dispatch.py
- tests/test_fxrates_executable.py

SUMMARY:
- **web-server:** `create_app()` returns a new FastAPI app each call, with a module-level `app`. `web_client()` returns a `TestClient` over a fresh app. `get_database` opens `open_database(database_dsn())` per request and closes it in a `finally`; `DatabaseDep` is the annotation for routes. `IsoDate`, `Amount`, and `OptionalIsoDate` are annotated types with validators only, so they work as path or query parameters and produce 422 on failure. No endpoints were added.
- **cli-entry:** `cli.main(argv) -> int` returns exit codes and never exits. The codes are 0 success, 1 operational (`OperationalError`), 2 usage (argparse errors, missing or unknown command), and 3 rejected file (a constant for handlers to return). The `fxrates` script activates `.venv` if present, changes to the app root, and runs `python -m cli`. No command is registered.
- **Tests:** `sh bin/test.sh` ran 67 tests, all passing (exit 0). These cover the validators over HTTP, the dependency against an isolated store in `tmp_path`, registry dispatch and exit codes via `cli_runner`, and one subprocess test for the executable's packaging.
- **Not run verbatim:** the blueprint's programmatic acceptance criteria were not executed as written. My tests mirror their assertions, but Drydock's harness owns the criterion verdicts.

Decisions made (listed so you can redirect):
- `fxrates` changes to the app root before running. This makes `data/app.db` resolve the same way from any directory, which is a behavior change for relative `DATABASE_PATH` values.
- A registered command name bypasses argparse and receives its raw arguments, so its own `--json` or `-h` reach its handler. argparse still handles help, unknown commands, and a missing command.
- Registering an existing name replaces its handler instead of raising. I added `unregister` so tests can clean up after themselves.
- `app_server/validation.py` imports `pydantic` directly. It is installed only as a transitive dependency of FastAPI, so it is not declared in `pyproject.toml`.

<blueprint-decisions>
[{"spec":"FEATURE-CliEntry.md","severity":"Low","subject":"Command routing and fxrates working directory","decision":"Registered command names bypass argparse and receive the raw remaining arguments, so command-specific options such as -h reach the handler. argparse still handles help, unknown commands, and a missing command, returning 2. The fxrates script changes into the application root before running python -m cli, so a relative DATABASE_PATH resolves from the root. Acceptable, or should the caller's working directory be preserved?"},{"spec":"FEATURE-WebServer.md","severity":"Low","subject":"Validator implementation dependency","decision":"The validators import pydantic.AfterValidator directly. pydantic is installed as a transitive dependency of fastapi but is not declared in pyproject.toml. Should it be declared explicitly through uv?"}]
</blueprint-decisions>

BLOCKERS:
- None.
