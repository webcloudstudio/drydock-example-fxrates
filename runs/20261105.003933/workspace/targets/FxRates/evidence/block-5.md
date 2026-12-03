# Evidence: Block 5 · Service (block-5)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 10371
- execution id: 20261105.012623.121Z-75404cf7

## Stories built
- Store parsed rates as exact text, replacing the same date and currency, in one write pass after validation. (rate-storage) [story]

## Acceptance tooling authorization
- FEATURE-RateStorage.md#98711dbb-405c-5d5d-894c-ca6d4ecd447d: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RateStorage.md#f168c56d-89ca-5665-838e-7163ec756299: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RateStorage.md#2571bf11-629d-5fa5-93db-cee49d45a28f: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-RateStorage.md (SP 1664)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: sqlite_compact.md (SP 3756)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- fxrates_app/rates.py
- tests/test_rate_storage.py

## Pre-build acceptance observation
- RED: 98711dbb-405c-5d5d-894c-ca6d4ecd447d (FEATURE-RateStorage.md)
  intent: Entries are stored as the exact published text, including a trailing zero, and the returned counts match the distinct dates and entries supplied.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "98711dbb-405c-5d5d-894c-ca6d4ecd447d.py", line 2, in <module>
        from fxrates_app.rates import store_history
    ModuleNotFoundError: No module named 'fxrates_app.rates'
- RED: f168c56d-89ca-5665-838e-7163ec756299 (FEATURE-RateStorage.md)
  intent: Storing the same entries twice leaves exactly the same rows, so a reload is idempotent.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "f168c56d-89ca-5665-838e-7163ec756299.py", line 2, in <module>
        from fxrates_app.rates import store_history
    ModuleNotFoundError: No module named 'fxrates_app.rates'
- RED: 2571bf11-629d-5fa5-93db-cee49d45a28f (FEATURE-RateStorage.md)
  intent: A changed value for an existing date and currency replaces the stored value, and other currencies on that date are untouched.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2571bf11-629d-5fa5-93db-cee49d45a28f.py", line 2, in <module>
        from fxrates_app.rates import store_history
    ModuleNotFoundError: No module named 'fxrates_app.rates'

## Post-build programmatic acceptance
- PASS: 98711dbb-405c-5d5d-894c-ca6d4ecd447d (FEATURE-RateStorage.md)
  intent: Entries are stored as the exact published text, including a trailing zero, and the returned counts match the distinct dates and entries supplied.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f168c56d-89ca-5665-838e-7163ec756299 (FEATURE-RateStorage.md)
  intent: Storing the same entries twice leaves exactly the same rows, so a reload is idempotent.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2571bf11-629d-5fa5-93db-cee49d45a28f (FEATURE-RateStorage.md)
  intent: A changed value for an existing date and currency replaces the stored value, and other currencies on that date are untouched.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the current state of the code.The parser exists. Next I'll check the generated persistence layer for `rates.replace_rate` and look at an existing test for style.The `rates` operations exist. I need the exact `replace_rate` signature and whether the store offers a single transaction for the "one write pass" requirement.The public API has no transaction wrapper for application code: `rollback_session` is for test isolation and would roll the writes back, and `execute_script` is forbidden here. So the "one write pass" will be a single loop of `replace_rate` calls that starts only after the parser has validated the whole file. I'll note that choice in the summary. Writing the module now:Now the tests, written in the project's style with the rollback fixture so each one leaves the store unchanged:Running the new tests against the project's `.venv`:The test file landed one directory too high, at `build/FxRates/tests/`, which is outside the authorized build directory. I created that file myself a moment ago, so I'll confirm it's the only thing there, delete it, and write it to the correct location.The `git status` output from the parent path lists the same new file, so I need to know whether `build/FxRates` and `application` are the same directory before deciding anything.`build/FxRates` is a separate worktree, and the authorized build directory is the `application` path under `.git/drydock-candidates`. The misplaced file is mine, untracked, and was created moments ago, so I'll delete it and write the same content to the authorized `application/tests/`.All 10 new tests pass. Next I'll run the three declared acceptance assertions verbatim from the spec, outside the project tree, plus the full project suite to check nothing else regressed.All three declared assertions and the full suite pass (130 tests). I'll remove my scratch script and confirm the set of files I changed.RESULT: SUCCESS

FILES CHANGED:
- fxrates_app/rates.py
- tests/test_rate_storage.py

SUMMARY:
- `rates.store_history(db, entries)` in `fxrates_app/rates.py` writes each `(date, currency, rate_text)` entry through `db.rates.replace_rate`, passing the rate text unchanged. It returns `(dates, rates)`: the distinct date count and the entry count. It does not parse or reformat rates, and it does not import a driver.
- `tests/test_rate_storage.py` has 10 tests. They cover exact text including a trailing zero, returning `str` rather than float, the count tuple (including zero entries), a one-shot iterable, idempotent reload, replacement of a changed value, other currencies left untouched, and no duplicate rows after replacement. Each test reads results back through `db.rates`.

Checks run:
- `.venv/bin/python -m pytest -q tests/test_rate_storage.py`: 10 passed.
- The three declared acceptance assertions (`rate-storage-exact-text`, `rate-storage-reload-unchanged`, `rate-storage-replace-changed`), run verbatim from the spec in a scratch script that I then deleted: all PASS.
- `.venv/bin/python -m pytest -q` (full project suite): 130 passed.
- I did not run `sources/run.sh`. That is the terminal story and is outside this block.

Choices to review:
- **"One write pass" is a loop, not one transaction.** The public `Database` API has no application-level transaction. `rollback_session` is for test isolation and would undo the writes, and `execute_script` is forbidden here. So each `replace_rate` call autocommits. The validation gate is the parser, which runs before `store_history` is called. If a write fails partway through, earlier rows stay written. A true single transaction would need a persistence-layer change, so I did not add one.
- Entries are materialised into a list once, so a generator is accepted.

Incident to note: my first write of the test file went to `build/FxRates/tests/`, one level above the authorized `application/` directory. That file was new and untracked, so I deleted it and rewrote the same content to `application/tests/`. Nothing outside the authorized directory remains changed by me.
