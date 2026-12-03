# Evidence: Block 7 · Service (block-7)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 8557
- execution id: 20261105.013653.155Z-830ff51c

## Stories built
- Report an unreadable or missing load file as an operational failure with exit 1. (load-unreadable) [story]

## Acceptance tooling authorization
- FEATURE-LoadUnreadable.md#881c003d-f135-5ce3-89c7-d5690a3fe7fd: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadUnreadable.md#8d4a928c-931b-5038-9483-07cf87eb4929: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadUnreadable.md#bc87f736-bd54-5775-8339-31c0c9623094: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-LoadUnreadable.md (SP 992)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: cli.md (SP 2689)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- fxrates_app/commands.py
- tests/test_load_command.py

## Pre-build acceptance observation
- GREEN (prepassed): 881c003d-f135-5ce3-89c7-d5690a3fe7fd (FEATURE-LoadUnreadable.md)
  intent: A path that does not exist exits 1 with nothing on stdout and stores nothing new.
  return code: 0
- GREEN (prepassed): 8d4a928c-931b-5038-9483-07cf87eb4929 (FEATURE-LoadUnreadable.md)
  intent: A path naming a directory cannot be read and exits 1 with nothing on stdout.
  return code: 0
- RED: bc87f736-bd54-5775-8339-31c0c9623094 (FEATURE-LoadUnreadable.md)
  intent: A file whose bytes are not valid text exits 1, not 3, with nothing on stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 3
    --- drydock: end values ---
    Traceback (most recent call last):
      File "bc87f736-bd54-5775-8339-31c0c9623094.py", line 10, in <module>
        assert code == 1
               ^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 881c003d-f135-5ce3-89c7-d5690a3fe7fd (FEATURE-LoadUnreadable.md)
  intent: A path that does not exist exits 1 with nothing on stdout and stores nothing new.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8d4a928c-931b-5038-9483-07cf87eb4929 (FEATURE-LoadUnreadable.md)
  intent: A path naming a directory cannot be read and exits 1 with nothing on stdout.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bc87f736-bd54-5775-8339-31c0c9623094 (FEATURE-LoadUnreadable.md)
  intent: A file whose bytes are not valid text exits 1, not 3, with nothing on stdout.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The load command already maps `OSError` (missing path, directory) to exit 1. The gap is the undecodable-file branch, which currently returns exit 3 and must return 1 per the spec. I'll check the test runner and baseline before editing.Baseline is 151 passing. Now I'll move the undecodable-file case to the operational path.Now I'll update the existing non-UTF-8 test, which pinned the old exit 3 behavior, and add the read-failure tests the spec calls for.The unreadable-file path now exits 1 with one stderr line, and the full suite passes (154 tests, up from 151).

RESULT: SUCCESS

FILES CHANGED:
- fxrates_app/commands.py
- tests/test_load_command.py

SUMMARY:
- `fxrates_app/commands.py`: `load()` now raises `OperationalError` for a `UnicodeDecodeError` instead of printing and returning exit 3. Missing paths and directories already went through the `OSError` branch to exit 1. All three read failures now exit 1 with empty stdout and one stderr line, before any store is opened. Exit 3 is still used for validation rejections.
- `tests/test_load_command.py`: the existing `test_non_utf8_file_is_rejected_with_exit_three` asserted the old behavior, so I changed it to expect exit 1. I added tests for undecodable bytes, a missing file, and a directory path. Each checks the exit status, empty stdout, one stderr line, and that no rows are stored by reading them back through `open_database`.

Checks run:
- `.venv/bin/python -m pytest -q` in the build directory: 154 passed (baseline was 151 passed before the change).
- Ran `cli_runner("load", ...)` directly against undecodable bytes, a missing path, and a directory. Results: exit 1, empty stdout, one stderr line each.

Not run: `sh bin/test.sh` (it writes a log under `data/logs/`; the pytest run covers the same tests) and `sh sources/run.sh` (terminal story, not part of this block). Nothing was committed, per the build rules. `sources/` and the protected Drydock paths were not touched.

BLOCKERS: none
