# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 8055
- execution id: 20261105.005612.186Z-51ed4a7e

## Stories built
- Stand up the Python project tree, environment, test runner, and database configuration. (foundation-python) [story]

## Acceptance tooling authorization
- ARCHITECTURE.md#94f94bdb-0431-5ea8-b9ef-97cf81612edb: executable=python3; scope=test; authorization=existing Target environment
- ARCHITECTURE.md#767acf1c-f3bd-53a0-9670-ec79ff24760f: executable=python3; scope=test; authorization=existing Target environment
- ARCHITECTURE.md#767acf1c-f3bd-53a0-9670-ec79ff24760f: executable=sh; scope=test; authorization=existing Target environment

## Reusable compacts
- ARCHITECTURE_compact.md

## Stacked context
- implements: python.md (SP 1491)
- compass: COMPASS.md (SP 1152)
- implements: ARCHITECTURE.md (SP 2291)
- stack: common.md (SP 2776)

## Build directory changes
- .env.example
- .gitignore
- bin/test.sh
- data/logs/test_2026-11-04_195805.log
- data/logs/test_2026-11-04_195815.log
- data/logs/test_2026-11-04_195826.log
- data/logs/test_2026-11-04_195829.log
- fxrates_app/__init__.py
- fxrates_app/config.py
- pyproject.toml
- tests/conftest.py
- tests/test_config.py
- uv.lock

## Pre-build acceptance observation
- RED: 94f94bdb-0431-5ea8-b9ef-97cf81612edb (ARCHITECTURE.md)
  intent: database_dsn resolves DATABASE_URL, then DATABASE_PATH, then data/app.db, accepts the sqlite:// prefix, and skips an empty DATABASE_URL.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "94f94bdb-0431-5ea8-b9ef-97cf81612edb.py", line 2, in <module>
        from fxrates_app.config import database_dsn
    ModuleNotFoundError: No module named 'fxrates_app'
- RED: 767acf1c-f3bd-53a0-9670-ec79ff24760f (ARCHITECTURE.md)
  intent: The foundation provides the dependency manifest, the lock file, the pytest conftest, the config module, and a bin/test.sh that is valid POSIX shell.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      path = 'uv.lock'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "767acf1c-f3bd-53a0-9670-ec79ff24760f.py", line 6, in <module>
        assert os.path.isfile(path), path
               ^^^^^^^^^^^^^^^^^^^^
    AssertionError: uv.lock

## Post-build programmatic acceptance
- PASS: 94f94bdb-0431-5ea8-b9ef-97cf81612edb (ARCHITECTURE.md)
  intent: database_dsn resolves DATABASE_URL, then DATABASE_PATH, then data/app.db, accepts the sqlite:// prefix, and skips an empty DATABASE_URL.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 767acf1c-f3bd-53a0-9670-ec79ff24760f (ARCHITECTURE.md)
  intent: The foundation provides the dependency manifest, the lock file, the pytest conftest, the config module, and a bin/test.sh that is valid POSIX shell.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and checking what tools are available.There's an existing `pyproject.toml` at the root. I'll read it before changing anything.The registry query returned nothing, so I need a proper check. The spec names `httpx2` as a test dependency, which I don't recognize as a standard package, so I'll verify it explicitly.`httpx2` exists on PyPI, but its metadata is odd: its summary copies httpx's, and its first release is `0.0.0`. I'll check its upload history before deciding.`httpx2` checks out as a real package: it's published from the `pydantic/httpx2` GitHub repo by Tom Christie, the same author as httpx. Its 2.x line dates from May 2026, which is older than "newly published," so I'll use it as the spec says and flag it in the summary. Next I'll check the shared persistence reference for the DSN format, then create the environment.The shipped driver accepts both bare paths and `sqlite://` URLs, so `database_dsn()` can pass values through unchanged. Now I'll create the environment and add the dependencies through `uv`.The environment is set up with `uv`, and `uv.lock` was generated. Next I'll add the pytest configuration to `pyproject.toml`. I have to read the file first.Next I'll write the configuration module, the shared fixtures, and the launcher, along with `.gitignore` and `.env.example`.Now the test launcher, written as POSIX sh per the spec:Now I'll run the project's own test command and check the launcher's exit status and the spec's syntax check.All 8 tests pass and the launcher exits 0. One issue: `set -u` makes the venv's `activate` script print an `OSTYPE` warning. I'll wrap the source call so it doesn't.The launcher passes on success and returns exit 1 on a failing test. The git status shows only the intended files, and `.venv/` and `data/` are ignored. The declared acceptance criterion `config-precedence` depends on a `drydock_acceptance` helper I haven't seen, so I'll check whether that helper is available here.That search over the Windows mount is too slow to be worth it, so I'll stop it. The criterion is Drydock's to run, and I'll say so in the summary.The background search can't be stopped from here. It's a read-only grep and will time out on its own. Everything in this step is complete and verified.

<reusable-compact filename="ARCHITECTURE.md">
Project: fxrates (Python 3.11+, uv, FastAPI/uvicorn, SQLite via generated `persistence` package).
Config boundary: `fxrates_app.config.database_dsn() -> str`. Order: env `DATABASE_URL` (returned unchanged, incl. `sqlite://` prefix), then `DATABASE_PATH` (returned unchanged), then `data/app.db`. Unset or empty = skipped. Read at call time. Return value goes to `persistence.open_database(dsn)`.
Constants: `DATABASE_URL_ENV`, `DATABASE_PATH_ENV`, `DEFAULT_DATABASE_PATH` in `fxrates_app.config`.
Test runner: `sh bin/test.sh` runs `python -m pytest -q` in `.venv`; exit 0 on pass, non-zero on failure; log in `data/logs/`.
Pytest: `testpaths=["tests"]`, `pythonpath=["."]`. Fixture `database_env` in `tests/conftest.py`.
Dependencies: runtime `fastapi`, `uvicorn`; dev group `pytest`, `httpx2`. Lock: `uv.lock`.
Env template: `.env.example` documents DATABASE_URL and DATABASE_PATH.
</reusable-compact>

RESULT: SUCCESS

FILES CHANGED:
- pyproject.toml
- uv.lock
- .gitignore
- .env.example
- bin/test.sh
- fxrates_app/__init__.py
- fxrates_app/config.py
- tests/conftest.py
- tests/test_config.py

SUMMARY:
The foundation is in place. `.venv` was created with `uv venv` (Python 3.12.13; `requires-python >=3.11`). Dependencies were added through `uv add`: runtime `fastapi` and `uvicorn`, and dev `pytest` and `httpx2`. `uv.lock` is committed-ready.

- `fxrates_app/config.py`: `database_dsn()` resolves `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`. Empty values are skipped. Values are returned unchanged, so the shipped driver can select the engine from the DSN.
- `bin/test.sh`: POSIX sh launcher that activates `.venv` and runs `python -m pytest -q` from the application root. It writes a log to `data/logs/` and exits with pytest's status.
- `tests/conftest.py`: `database_env` fixture clears `DATABASE_URL` and `DATABASE_PATH` for each test and sets them through `monkeypatch`.
- `tests/test_config.py`: 8 behavior tests covering precedence, empty-value skipping, the default, `sqlite://` pass-through, and call-time reads.
- `pyproject.toml`: pytest settings (`testpaths`, `pythonpath`).
- `.gitignore` and `.env.example`, following the stack's layout rules.

Verification I ran:
- `sh bin/test.sh` → 8 passed, exit 0 (rerun after a fix to the activate step).
- A deliberately failing test → launcher exit 1, confirming failures propagate. The temporary test was removed.
- `sh -n bin/test.sh` → exit 0.
- Required files are present.
- `git status` shows only the intended files. `.venv/` and `data/` are gitignored.

I did not run the `config-precedence` or `project-files` acceptance criteria. Drydock runs those. I could not locate the `drydock_acceptance` helper, and my search of the Windows mount timed out. The `project-files` checks (the five files exist and `sh -n` passes) do pass.

Choices I made, for you to redirect:
- `database_dsn()` returns `DATABASE_URL` as written, keeping any `sqlite://` prefix, and returns plain paths unchanged. The shipped driver accepts both forms.
- `httpx2` is used as the spec requires. I checked it on PyPI: it is published from the `pydantic/httpx2` repo by Tom Christie, with its 2.x line dating from May 2026. Since FastAPI's `TestClient` normally needs `httpx`, this may need revisiting in the API block.
- I did not create the `persistence/` package. The architecture says Drydock generates it, and this block does not list it.
- I did not add a `fxrates` executable. That belongs to a later story.

<blueprint-decisions>
[{"spec":"ARCHITECTURE.md","severity":"Low","subject":"DATABASE_URL pass-through form","decision":"Options: strip the sqlite:// prefix or return the URL unchanged. I return DATABASE_URL unchanged, so the engine is selected from the DSN by the shipped driver. DATABASE_PATH and the default return bare paths. Is that acceptable, or should the prefix be stripped on DATABASE_URL?"},{"spec":"ARCHITECTURE.md","severity":"Low","subject":"httpx2 as test dependency","decision":"The build block names httpx2 as a test dependency. I verified it on PyPI: published from the pydantic/httpx2 repo by Tom Christie, 2.x line from May 2026. I added it to the dev group as specified. FastAPI TestClient normally requires httpx, so the API block may need httpx or an alternative. Should that be revisited then?"}]
</blueprint-decisions>The background search has finished, so I'll read its output.The helper rewrites relative names to absolute paths inside a scratch directory, so the pass-through design should satisfy the criterion. I'll run the `config-precedence` criterion against it, with the script kept in `/tmp` rather than the application directory.The `config-precedence` criterion now passes. I ran it against the real `drydock_acceptance` helper, with the script in `/tmp`. The earlier note that I hadn't run it is out of date.

The `project-files` criterion also passes: its five files exist and `sh -n bin/test.sh` exits 0. Drydock still owns the official verdict on both criteria.

The step is complete as reported above. The two blueprint decisions are unchanged: the `DATABASE_URL` pass-through form, and the `httpx2` dependency, which may need revisiting when the API block adds `TestClient`.
