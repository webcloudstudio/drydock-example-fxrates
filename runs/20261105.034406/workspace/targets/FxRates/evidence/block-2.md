# Evidence: Block 2 · Foundational (block-2)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 14529
- execution id: 20261105.035938.106Z-562ce859

## Stories built
- Declare the rates schema and generated persistence operations. (persistence-foundation) [story]
- Establish the fxrates executable and in-process CLI runner interface. (cli-foundation) [story]

## Acceptance tooling authorization
- DATABASE.md#1069cd83-46a9-57ee-bf2c-cabd95f6224b: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#f3c2280c-7f06-59ec-a20d-f4cd8239d9e8: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#a100fd53-fbda-5ce9-a542-fd2e84d7d5d9: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-CLI-Foundation.md#9f5ca040-de44-5fcf-ba35-cd67ad29696a: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-CLI-Foundation.md#d3aca8e1-d851-5ce8-abc7-94fb71969957: python-package=pytest; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 752)
- implements: DATABASE.md (SP 1596)
- stack: persistence.md (SP 5007)
- stack: sqlite.md (SP 2725)
- implements: FEATURE-CLI-Foundation.md (SP 530)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE.md (SP 1596)
- stack: common_compact.md (SP 1079)
- stack: cli.md (SP 1755)

## Build directory changes
- cli/__init__.py
- cli/__main__.py
- cli/commands.py
- cli/parser.py
- cli/testing.py
- data/app.db-shm
- data/app.db-wal
- fxrates
- tests/test_cli_foundation.py
- tests/test_rates_persistence_foundation.py

## Pre-build acceptance observation
- RED: 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 9f5ca040-de44-5fcf-ba35-cd67ad29696a (FEATURE-CLI-Foundation.md)
  intent: The root executable exists and the CLI main and in-process runner expose their declared interfaces.
  error: foundation not built: `cli` is the package the cli foundation (cli.md) builds, and the build directory has no `cli/`. The criterion exercises the built application, so it was not run.
- RED: d3aca8e1-d851-5ce8-abc7-94fb71969957 (FEATURE-CLI-Foundation.md)
  intent: The in-process runner returns an exit code and captured output streams for a command invocation.
  error: foundation not built: `cli` is the package the cli foundation (cli.md) builds, and the build directory has no `cli/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9f5ca040-de44-5fcf-ba35-cd67ad29696a (FEATURE-CLI-Foundation.md)
  intent: The root executable exists and the CLI main and in-process runner expose their declared interfaces.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d3aca8e1-d851-5ce8-abc7-94fb71969957 (FEATURE-CLI-Foundation.md)
  intent: The in-process runner returns an exit code and captured output streams for a command invocation.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- `cli/__init__.py`
- `cli/__main__.py`
- `cli/commands.py`
- `cli/parser.py`
- `cli/testing.py`
- `fxrates`
- `tests/test_cli_foundation.py`
- `tests/test_rates_persistence_foundation.py`

SUMMARY:
Added the executable and in-process CLI runner, with parsing and dispatch separated. The generated persistence files already matched the rates schema and operations, so I left them unchanged. Verified with `.venv/bin/pytest -q`: **12 passed**.

BLOCKERS:
- None.
