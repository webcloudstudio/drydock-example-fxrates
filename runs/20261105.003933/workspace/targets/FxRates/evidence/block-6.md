# Evidence: Block 6 · Service (block-6)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 10379
- execution id: 20261105.013110.497Z-aff9fb48

## Stories built
- Implement fxrates load, reporting the stored counts and exiting 3 for a rejected file. (load-command) [story]

## Acceptance tooling authorization
- FEATURE-LoadCommand.md#c9ae7540-8dc5-5246-abec-87ca48223081: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadCommand.md#6dc0fffb-3c9f-5abd-ad4e-e21fc9c5b24e: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadCommand.md#ea184623-7a14-50e5-bfc8-5ba7149178e9: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadCommand.md#e00fb378-1d9f-58d2-bece-58788d623c0e: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadCommand.md#71927b7a-ceb1-513c-9ebc-73500a94ea4f: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadCommand.md#229d6870-bdf1-573b-b108-cc284ace0a0f: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-LoadCommand.md (SP 2740)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: cli.md (SP 2689)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- fxrates_app/commands.py
- fxrates_app/loading.py
- tests/test_load_command.py

## Pre-build acceptance observation
- RED: c9ae7540-8dc5-5246-abec-87ca48223081 (FEATURE-LoadCommand.md)
  intent: Loading a valid file prints the header line and the counts derived from the fixture, stores every non-N/A rate as published text, and stores nothing for N/A.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c9ae7540-8dc5-5246-abec-87ca48223081.py", line 21, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: 6dc0fffb-3c9f-5abd-ad4e-e21fc9c5b24e (FEATURE-LoadCommand.md)
  intent: Loading the same file twice reports the same counts both times and leaves the stored rows unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code1 = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6dc0fffb-3c9f-5abd-ad4e-e21fc9c5b24e.py", line 17, in <module>
        assert code1 == 0
               ^^^^^^^^^^
    AssertionError
- RED: ea184623-7a14-50e5-bfc8-5ba7149178e9 (FEATURE-LoadCommand.md)
  intent: A file with a valid header and no data rows loads successfully and reports zero dates and zero rates.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ea184623-7a14-50e5-bfc8-5ba7149178e9.py", line 12, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: e00fb378-1d9f-58d2-bece-58788d623c0e (FEATURE-LoadCommand.md)
  intent: A file with a valid first row and an invalid rate on a later row exits 3, prints nothing to stdout, and stores nothing, including the valid first row.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e00fb378-1d9f-58d2-bece-58788d623c0e.py", line 18, in <module>
        assert code == 3
               ^^^^^^^^^
    AssertionError
- RED: 71927b7a-ceb1-513c-9ebc-73500a94ea4f (FEATURE-LoadCommand.md)
  intent: A file that repeats a date is rejected with exit 3 and stores nothing.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "71927b7a-ceb1-513c-9ebc-73500a94ea4f.py", line 17, in <module>
        assert code == 3
               ^^^^^^^^^
    AssertionError
- GREEN (prepassed): 229d6870-bdf1-573b-b108-cc284ace0a0f (FEATURE-LoadCommand.md)
  intent: Running load with no file argument is a usage error that exits 2 with nothing on stdout.
  return code: 0

## Post-build programmatic acceptance
- PASS: c9ae7540-8dc5-5246-abec-87ca48223081 (FEATURE-LoadCommand.md)
  intent: Loading a valid file prints the header line and the counts derived from the fixture, stores every non-N/A rate as published text, and stores nothing for N/A.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 6dc0fffb-3c9f-5abd-ad4e-e21fc9c5b24e (FEATURE-LoadCommand.md)
  intent: Loading the same file twice reports the same counts both times and leaves the stored rows unchanged.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ea184623-7a14-50e5-bfc8-5ba7149178e9 (FEATURE-LoadCommand.md)
  intent: A file with a valid header and no data rows loads successfully and reports zero dates and zero rates.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e00fb378-1d9f-58d2-bece-58788d623c0e (FEATURE-LoadCommand.md)
  intent: A file with a valid first row and an invalid rate on a later row exits 3, prints nothing to stdout, and stores nothing, including the valid first row.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 71927b7a-ceb1-513c-9ebc-73500a94ea4f (FEATURE-LoadCommand.md)
  intent: A file that repeats a date is rejected with exit 3 and stores nothing.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 229d6870-bdf1-573b-b108-cc284ace0a0f (FEATURE-LoadCommand.md)
  intent: Running load with no file argument is a usage error that exits 2 with nothing on stdout.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The build directory has the ECB parser, rate storage, and CLI registry in place. `load` is the only missing piece, so I'll add a shared `load_csv_text` pipeline, register the command, and write tests beside it.Now the tests, written to read state back through the store and check exit codes rather than scraping output.That last test adds nothing, so I'll drop it and its import before running anything.Now I'll run the new tests, then the full suite, using whichever interpreter here can import the dependencies.The test file landed one directory too high (`build/FxRates/tests/`), outside the authorized build directory. I created it just now, so I'll move it into `application/tests/` and remove the stray copy.The file is now in the application tree and git status shows only my intended changes. The `rmdir` correctly refused to remove the non-empty `build/FxRates/tests/` directory, so nothing else was touched. Running the tests from the application directory:All 21 new tests pass. Next, the full suite, plus a smoke run of the real `./fxrates load` executable against a throwaway store so the exit code and stdout are checked outside the in-process runner.`fxrates load` is implemented and the full suite passes: 151 tests, exit 0. Its 21 new tests are in `tests/test_load_command.py`.

I did not run `sh bin/test.sh`, because the build directory's `.venv` is empty. I ran `python3 -m pytest -q` with the drydock venv's Python 3.12 instead.

Choices I made:
- **Validate before opening the store.** The spec lists "open the store, then parse". I parse and validate first, so a rejected file never touches or creates the store. The spec's guardrail (nothing stored on rejection) still holds.
- **Non-UTF-8 input counts as a rejected file (exit 3).** The spec doesn't cover it; I treated undecodable bytes as an invalid file.
- **A missing or unreadable file is an operational error (exit 1).** It is not a rejected file.
- **Stores are written row by row, not in one transaction.** The persistence API has no public transaction helper. Validation runs first, so a partial write could only follow a database error mid-load.

Checks run:
- `python3 -m pytest -q` in the application directory: 151 passed, exit 0.
- `./fxrates load` against a temp store, using the supplied January file: `dates,rates` / `22,176`, exit 0.
- Same store, `sources/eurofxref-hist_bad.csv`: exit 3, one stderr line, nothing on stdout.
- `./fxrates load` with no file: exit 2.

I created `tests/test_load_command.py` in the wrong directory first (the build directory's parent, outside the authorized application directory). I moved it into the application's `tests/` and removed nothing else. The stray location now holds only pre-existing content.

RESULT: SUCCESS

FILES CHANGED:
- fxrates_app/loading.py
- fxrates_app/commands.py
- tests/test_load_command.py

SUMMARY:
Added `load_csv_text(text) -> (dates, rates)` in `fxrates_app/loading.py`. It validates with `ecb.parse_history`, then opens the store and writes through `rates.store_history`. `fxrates_app/commands.py` gains a `load` handler, registered in `register_commands`. It takes exactly one file argument. Success prints `dates,rates` and `<dates>,<rates>` and exits 0. A rejected file exits 3 with one stderr line and nothing stored. Wrong argument count exits 2. An unreadable file exits 1. The 21 new tests cover the declared acceptance behaviors and the edge cases above. Full suite: 151 passed.

<blueprint-decisions>
[{"spec":"FEATURE-LoadCommand.md","severity":"Low","subject":"Order of validation and store open in load_csv_text","decision":"The spec lists opening the store before parsing. I parse and validate the whole file first, then open the store, so a rejected file performs no store access and does not create a missing store file. Stored results are identical. Is that acceptable, or should the spec's order be kept?"}]
</blueprint-decisions>

BLOCKERS:
- None. The build directory's `.venv` is empty, so tests ran under the drydock venv's Python rather than the project's `uv` environment.
