# Evidence: Block 2 · Foundational (block-2)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 19769
- execution id: -

## Stories built
- Declare the rates table and its repository operations and generate the persistence package. (database) [story]

## Acceptance tooling authorization
- DATABASE.md#3190b0f3-a265-54ba-ad94-43ca3d90e2a2: executable=python3; scope=test; authorization=existing Target environment
- DATABASE.md#0766c63d-12cb-5170-94b0-7e33f77ee56b: executable=python3; scope=test; authorization=existing Target environment
- DATABASE.md#6baeb8ce-ba41-5743-bc34-8071636e490b: executable=python3; scope=test; authorization=existing Target environment
- DATABASE.md#9232a514-9557-5c4e-a873-026623af4b39: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: DATABASE.md (SP 3615)
- stack: common_compact.md (SP 1653)
- stack: persistence.md (SP 7674)
- stack: sqlite.md (SP 4176)

## Pre-build acceptance observation
- RED: 3190b0f3-a265-54ba-ad94-43ca3d90e2a2 (DATABASE.md)
  intent: Upserting the same date and currency twice leaves one row holding the latest published text, read back through list_by_date.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 0766c63d-12cb-5170-94b0-7e33f77ee56b (DATABASE.md)
  intent: list_all returns every stored rate ordered by date then currency; the criterion filters to its own rows because the store may hold other data.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 6baeb8ce-ba41-5743-bc34-8071636e490b (DATABASE.md)
  intent: list_by_date returns only the rates published on the requested date, ordered by currency ascending, and an empty list for a date with none.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 9232a514-9557-5c4e-a873-026623af4b39 (DATABASE.md)
  intent: list_by_currency filters by currency and by inclusive optional date bounds and orders by date ascending; fixtures span the bounds so each filter changes the result.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: 3190b0f3-a265-54ba-ad94-43ca3d90e2a2 (DATABASE.md)
  intent: Upserting the same date and currency twice leaves one row holding the latest published text, read back through list_by_date.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 0766c63d-12cb-5170-94b0-7e33f77ee56b (DATABASE.md)
  intent: list_all returns every stored rate ordered by date then currency; the criterion filters to its own rows because the store may hold other data.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 6baeb8ce-ba41-5743-bc34-8071636e490b (DATABASE.md)
  intent: list_by_date returns only the rates published on the requested date, ordered by currency ascending, and an empty list for a date with none.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 9232a514-9557-5c4e-a873-026623af4b39 (DATABASE.md)
  intent: list_by_currency filters by currency and by inclusive optional date bounds and orders by date ascending; fixtures span the bounds so each filter changes the result.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
