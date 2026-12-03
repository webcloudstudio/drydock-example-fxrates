# Evidence: Block 14 · Service (block-14)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 6204
- execution id: 20261105.030348.320Z-b1569b77

## Stories built
- Ensure bin/test.sh runs the whole offline pytest suite and exits zero. (quality-offline) [story]

## Acceptance tooling authorization
- FEATURE-OfflineTests.md#540ed882-8056-56e2-988d-b983e77b3d96: executable=sh; scope=test; authorization=existing Target environment
- FEATURE-OfflineTests.md#540ed882-8056-56e2-988d-b983e77b3d96: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-OfflineTests.md#0bc52da1-1024-5f3d-892a-e6a00d2bf4cf: executable=sh; scope=test; authorization=existing Target environment
- FEATURE-OfflineTests.md#0bc52da1-1024-5f3d-892a-e6a00d2bf4cf: executable=unshare; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-OfflineTests.md (SP 1237)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- data/logs/test_2026-11-04_220356.log
- data/logs/test_2026-11-04_220456.log
- data/logs/test_2026-11-04_220554.log
- data/logs/test_2026-11-04_220631.log
- data/logs/test_2026-11-04_220718.log
- data/logs/test_2026-11-04_220757.log
- data/logs/test_2026-11-04_220842.log
- data/logs/test_2026-11-04_220929.log
- tests/conftest.py
- tests/test_network_guard.py

## Pre-build acceptance observation
- GREEN (prepassed): 540ed882-8056-56e2-988d-b983e77b3d96 (FEATURE-OfflineTests.md)
  intent: bin/test.sh run from the application root exits 0, which holds only when every test in the project's own pytest suite passes.
  return code: 0
  stdout:
    === test started at 2026-11-04 22:01:30 ===
    Working dir: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application
    ---
    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    .............                                                            [100%]
    301 passed in 18.62s
    === test finished at 2026-11-04 22:01:53 with exit 0 ===
- GREEN (prepassed): 0bc52da1-1024-5f3d-892a-e6a00d2bf4cf (FEATURE-OfflineTests.md)
  intent: With network access removed from the process by a user and network namespace, bin/test.sh still exits 0, so the suite needs no network; the check applies when the unshare executable is present.
  return code: 0
  stdout:
    === test started at 2026-11-04 22:01:55 ===
    Working dir: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application
    ---
    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    .............                                                            [100%]
    301 passed in 16.18s
    === test finished at 2026-11-04 22:02:17 with exit 0 ===

## Post-build programmatic acceptance
- PASS: 540ed882-8056-56e2-988d-b983e77b3d96 (FEATURE-OfflineTests.md)
  intent: bin/test.sh run from the application root exits 0, which holds only when every test in the project's own pytest suite passes.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    === test started at 2026-11-04 22:11:33 ===
    Working dir: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application
    ---
    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 70%]
    ........................................................................ [ 94%]
    .................                                                        [100%]
    305 passed in 24.08s
    === test finished at 2026-11-04 22:12:02 with exit 0 ===
- PASS: 0bc52da1-1024-5f3d-892a-e6a00d2bf4cf (FEATURE-OfflineTests.md)
  intent: With network access removed from the process by a user and network namespace, bin/test.sh still exits 0, so the suite needs no network; the check applies when the unshare executable is present.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    === test started at 2026-11-04 22:12:07 ===
    Working dir: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application
    ---
    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 70%]
    ............................s........................................... [ 94%]
    .................                                                        [100%]
    304 passed, 1 skipped in 29.10s
    === test finished at 2026-11-04 22:12:46 with exit 0 ===

## Build summary
I'll start by inspecting the build directory to see what already exists.The project is largely built. Next I'll read the test runner, the conftest, and the current test status.The suite already passes: 301 tests, exit 0. Before calling this done I need to check the spec's specific requirements: a non-loopback socket denial fixture, and the network-denied run.Two gaps against the spec: there is no autouse non-loopback socket guard in `conftest.py`, and I haven't yet checked whether any test reaches the working database. I'll check the subprocess tests and the stubbed fetch, and run the network-denied check as it stands.Both runs pass: the normal run and the network-denied `unshare -rn` run. The remaining gap is the spec's autouse guard, so I'll add it to `conftest.py`. It will block `connect`/`connect_ex` to any non-loopback host while leaving local Unix sockets alone.Next I'll add a test that proves the guard works in both directions: a remote connection is refused, and a loopback connection still succeeds.Now I'll run the new guard tests on their own, then the full suite under the normal run and the network-denied run.The network-denied run failed on my new loopback test. Under `unshare -rn` the loopback interface is down, so a real loopback connection can't work there at all. That's an environment limit, not a guard bug. I'll make that test skip only when loopback can't be bound, and cover the always-available local path with a Unix socket test.The bind probe passes with `lo` down, but the connect fails with ENETUNREACH. The skip check needs to test a real loopback connect, not just a bind.Both runs now exit 0. I'll do one quick coverage check of the spec's named areas (rounding, error statuses, effective date) against the existing test names.The offline suite now runs the full pytest suite and exits 0, both normally and with network access removed (`unshare -rn`). The guard that denies non-loopback sockets was the one missing piece; I added it.

**Changes**
- `tests/conftest.py`: an autouse fixture, `deny_non_loopback_sockets`, makes `connect` and `connect_ex` raise `OSError` for any non-loopback address. Unix-socket connections and `localhost` are still allowed.
- `tests/test_network_guard.py` (new): tests that a remote connection is refused, that `connect_ex` reports the refusal, and that Unix-socket and loopback connections still work. The loopback test is skipped when loopback can't carry a connection, which is the case under `unshare -rn`.

**Test runs**
- `sh bin/test.sh`: 305 passed, exit 0. Log: `data/logs/test_2026-11-04_220929.log`.
- `unshare -rn sh bin/test.sh`: 304 passed, 1 skipped (the loopback test), exit 0.

**Existing coverage:** the suite already covered the commands, load rules, endpoints, effective-date rule, half-to-even rounding and error statuses, and it already used the stubbed `fetch.download_archive`. Nothing in the tests opens the configured working database; the `database_env` fixture clears the database variables for each test.

**Decision for review (Low):** the loopback TCP test skips when the loopback interface is down, rather than failing. The Unix-socket test covers the allowed path without that dependency, so the guard's allow branch is still exercised under network denial.

Nothing was staged or committed. `.drydock-tests/` was already untracked before this step and I left it alone.

RESULT: SUCCESS

FILES CHANGED:
- tests/conftest.py
- tests/test_network_guard.py

SUMMARY:
`sh bin/test.sh` runs the whole offline pytest suite and exits 0 (305 passed). The same suite also passes with the network removed via `unshare -rn sh bin/test.sh` (304 passed, 1 skipped, exit 0). Added the autouse non-loopback socket guard the spec requires, plus tests proving the guard refuses remote connections and still allows local ones.

<blueprint-decisions>
[{"spec":"FEATURE-OfflineTests.md","severity":"Low","subject":"Loopback TCP guard test skips when loopback is down","decision":"Under a network namespace with the loopback interface down, a real 127.0.0.1 connection cannot succeed. I skip the TCP loopback allow test in that case and cover the allow branch with an always-available Unix-socket test. Is that acceptable, or should the loopback test be required to run?"}]
</blueprint-decisions>
