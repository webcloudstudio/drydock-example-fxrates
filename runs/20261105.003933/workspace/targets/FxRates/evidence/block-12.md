# Evidence: Block 12 · Service (block-12)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 12219
- execution id: 20261105.023902.277Z-5802509d

## Stories built
- Refuse malformed requests with 422 and confirm unknown currencies give 404 across the API. (request-validation) [story]
- Refuse usage errors with exit code 2. (cli-usage) [story]

## Acceptance tooling authorization
- FEATURE-CliUsage.md#9c804f92-74c6-5828-be8f-494806e293d6: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliUsage.md#69d5ed3e-644e-57e3-8e81-8d0cd850178e: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliUsage.md#5f208b0a-c33b-5743-8424-038dc1e8b11b: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliUsage.md#b516c68c-7941-5185-8747-f62d1651a5d3: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliUsage.md#517e987a-06a0-51fd-b796-b78c569210ac: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#be8c5f05-d310-58ed-83ad-92eefa08b53d: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#be8c5f05-d310-58ed-83ad-92eefa08b53d: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#8b4a66f2-91f2-5bca-89c4-f52ff9d7551e: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#8b4a66f2-91f2-5bca-89c4-f52ff9d7551e: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#e368f219-221d-5f2f-a405-56bf19d2288c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#e368f219-221d-5f2f-a405-56bf19d2288c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#154667f9-8c5d-5d12-bf19-b18dd21dc311: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RequestValidation.md#154667f9-8c5d-5d12-bf19-b18dd21dc311: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-RequestValidation.md (SP 1774)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: fastapi_compact.md (SP 1122)
- implements: FEATURE-CliUsage.md (SP 1612)
- stack: cli.md (SP 2689)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- data/logs/test_2026-11-04_214051.log

## Pre-build acceptance observation
- GREEN (prepassed): 9c804f92-74c6-5828-be8f-494806e293d6 (FEATURE-CliUsage.md)
  intent: Invoking the executable with no command is a usage error: exit 2 with nothing on standard output.
  return code: 0
- GREEN (prepassed): 69d5ed3e-644e-57e3-8e81-8d0cd850178e (FEATURE-CliUsage.md)
  intent: A command name that is not registered is a usage error: exit 2 with nothing on standard output.
  return code: 0
- GREEN (prepassed): 5f208b0a-c33b-5743-8424-038dc1e8b11b (FEATURE-CliUsage.md)
  intent: Each of init, load, fetch and serve refuses a wrong number of arguments with exit 2 and empty standard output; the cases cover too few and too many.
  return code: 0
- GREEN (prepassed): b516c68c-7941-5185-8747-f62d1651a5d3 (FEATURE-CliUsage.md)
  intent: serve --port rejects values that are not integers, including a decimal, with exit 2 before anything is bound.
  return code: 0
- GREEN (prepassed): 517e987a-06a0-51fd-b796-b78c569210ac (FEATURE-CliUsage.md)
  intent: A correctly formed command is not treated as a usage error: init against a fresh scratch store exits 0 with nothing on standard output.
  return code: 0
- GREEN (prepassed): be8c5f05-d310-58ed-83ad-92eefa08b53d (FEATURE-RequestValidation.md)
  intent: Path and query dates that are malformed or not real calendar days give 422 on all three routes.
  return code: 0
- GREEN (prepassed): 8b4a66f2-91f2-5bca-89c4-f52ff9d7551e (FEATURE-RequestValidation.md)
  intent: A malformed amount and each missing required query parameter give 422.
  return code: 0
- GREEN (prepassed): e368f219-221d-5f2f-a405-56bf19d2288c (FEATURE-RequestValidation.md)
  intent: An unknown currency gives 404 and not 422 on /convert and /history; a seeded publication on the requested date ensures the 404 comes from the missing currency and not from a missing date.
  return code: 0
- GREEN (prepassed): 154667f9-8c5d-5d12-bf19-b18dd21dc311 (FEATURE-RequestValidation.md)
  intent: A request for a date earlier than every stored publication gives 404 and not 422, on /rates and /convert.
  return code: 0

## Post-build programmatic acceptance
- PASS: 9c804f92-74c6-5828-be8f-494806e293d6 (FEATURE-CliUsage.md)
  intent: Invoking the executable with no command is a usage error: exit 2 with nothing on standard output.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 69d5ed3e-644e-57e3-8e81-8d0cd850178e (FEATURE-CliUsage.md)
  intent: A command name that is not registered is a usage error: exit 2 with nothing on standard output.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f208b0a-c33b-5743-8424-038dc1e8b11b (FEATURE-CliUsage.md)
  intent: Each of init, load, fetch and serve refuses a wrong number of arguments with exit 2 and empty standard output; the cases cover too few and too many.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b516c68c-7941-5185-8747-f62d1651a5d3 (FEATURE-CliUsage.md)
  intent: serve --port rejects values that are not integers, including a decimal, with exit 2 before anything is bound.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 517e987a-06a0-51fd-b796-b78c569210ac (FEATURE-CliUsage.md)
  intent: A correctly formed command is not treated as a usage error: init against a fresh scratch store exits 0 with nothing on standard output.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: be8c5f05-d310-58ed-83ad-92eefa08b53d (FEATURE-RequestValidation.md)
  intent: Path and query dates that are malformed or not real calendar days give 422 on all three routes.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8b4a66f2-91f2-5bca-89c4-f52ff9d7551e (FEATURE-RequestValidation.md)
  intent: A malformed amount and each missing required query parameter give 422.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e368f219-221d-5f2f-a405-56bf19d2288c (FEATURE-RequestValidation.md)
  intent: An unknown currency gives 404 and not 422 on /convert and /history; a seeded publication on the requested date ensures the 404 comes from the missing currency and not from a missing date.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 154667f9-8c5d-5d12-bf19-b18dd21dc311 (FEATURE-RequestValidation.md)
  intent: A request for a date earlier than every stored publication gives 404 and not 422, on /rates and /convert.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Much of this already exists. Let me read the validation, routes, and CLI code.Validation and dispatch are already in place. Next I'll check the command handlers for argument counts and `--port`, then run the suite to see where things stand.The validators, route wiring, and command argument checks look complete on reading. I'll run the project suite to confirm the current state rather than assume it.The suite is green: 275 passed. Now I'll check whether the declared acceptance assertions for these two stories are actually exercised, and run them against the code.Existing tests cover many of these cases. To see what the declared assertions actually do, I'll run each assertion body directly against the code. The script lives in `/tmp`, outside the build directory.The failure came from my harness, not the code: I cleared `DATABASE_URL`, so the app read `data/app.db` while `db_session()` wrote elsewhere. I'll rerun against a scratch store in `/tmp` so the real `data/` is untouched.Still failing, and this time the store is clean, so the cause is more likely how `db_session()` isolates writes. I'll check how it works and how the existing route tests seed data.`db_session()` writes inside a rollback transaction, and the app opens its own connection, so the seeded row can't be visible to the request. I'll check the harness plugin to see whether it shares the connection under acceptance.The rollback session only shares its connection when the acceptance harness sets `_harness`. Outside the harness, the seeded row is in an uncommitted transaction that the app can't see. That explains my failure without implying a code defect. To check the actual behavior, I'll seed with normal autocommit writes instead.Behavior is correct: 404 for unknown currency on both sides and on history, 200 for the known pair. Before deciding what to add, I'll check which usage-error and validation cases the existing tests already cover.Existing tests already cover nearly every declared case. One thing to confirm: my first probe ran with `DATABASE_URL` empty, so `db_session()` may have touched the project's `data/app.db`. I'll verify that no seeded row was left behind, then run the project's own verification script.Both stories were already implemented in the build directory, so this step needed no code changes.

**Checks run**

- `sh bin/test.sh`: 275 passed, exit 0 (log in `data/logs/`).
- Ran each declared assertion from FEATURE-RequestValidation.md and FEATURE-CliUsage.md directly against the code in a scratch store under `/tmp`. Malformed dates, convert parameters, date before first publication, all four usage-error cases, the argument-count cases, and the `--port` cases all pass.
- Unknown currency, checked with autocommit seeding: `known→EUR` gives 200; `known→unknown` and `unknown→known` give 404; `/history/unknown` gives 404.

**One unverified point**

The `validation-unknown-currency-is-404` assertion seeds its row inside `db_session()`, which runs in a rollback transaction on its own connection. Outside the acceptance harness, the app's separate connection can't see that row, so the known-currency `/convert` returns 404 instead of 200. The code path is correct when the row is committed. Under the harness, `rollback_session` shares the harness connection (`persistence/db.py:377`), so it probably passes there, but I could not run it under the harness to confirm. I have not emitted `AC_BROKEN` for it.

I also confirmed my probe left no rows in `data/app.db`.

**Files changed:** none.

RESULT: SUCCESS

FILES CHANGED:
- (none)

SUMMARY:
The validators in `app_server/validation.py` and the route wiring in `app_server/routes.py` already return 422 for malformed or impossible dates, malformed amounts, and missing parameters, and 404 for unknown currencies. The CLI in `cli/` and `fxrates_app/commands.py` already returns exit 2 with empty stdout for no command, an unknown command, wrong argument counts, and a non-integer `--port`. Existing tests in `tests/test_validation.py`, `tests/test_convert.py`, `tests/test_http_routes.py`, `tests/test_cli_dispatch.py`, `tests/test_fxrates_executable.py`, and the per-command test files cover these cases. The full suite passes.

BLOCKERS:
- None for the code. The `validation-unknown-currency-is-404` assertion's pass or fail depends on the acceptance harness sharing the seeding connection, which I could not run here.
