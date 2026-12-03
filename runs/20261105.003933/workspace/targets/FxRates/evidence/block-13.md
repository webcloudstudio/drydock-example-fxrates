# Evidence: Block 13 · Service (block-13)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 8834
- execution id: 20261105.025554.365Z-dea8922c

## Stories built
- Provide help text for every command. (cli-help) [story]

## Acceptance tooling authorization
- FEATURE-CliHelp.md#876c4000-2534-5c77-a10d-1d19c7716030: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliHelp.md#1ca94e95-d1b7-5251-9b5e-6a950a0297b1: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliHelp.md#856ce833-755c-58a0-9e07-b074fcef2fd6: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-CliHelp.md#1f18dddf-de61-5731-b1ff-e7cad3ab3e2a: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-CliHelp.md (SP 1290)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: cli.md (SP 2689)

## Build directory changes
- data/app.db
- data/app.db-shm
- data/app.db-wal
- data/logs/test_2026-11-04_215706.log
- fetch.py
- fxrates_app/commands.py
- tests/test_cli_help.py

## Pre-build acceptance observation
- GREEN (prepassed): 876c4000-2534-5c77-a10d-1d19c7716030 (FEATURE-CliHelp.md)
  intent: The top-level --help request exits 0 and prints non-empty help text on standard output.
  return code: 0
- RED: 1ca94e95-d1b7-5251-9b5e-6a950a0297b1 (FEATURE-CliHelp.md)
  intent: Each of init, load, fetch and serve answers --help with exit 0 and non-empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      command = 'init'
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1ca94e95-d1b7-5251-9b5e-6a950a0297b1.py", line 5, in <module>
        assert code == 0, command
               ^^^^^^^^^
    AssertionError: init
- RED: 856ce833-755c-58a0-9e07-b074fcef2fd6 (FEATURE-CliHelp.md)
  intent: Help requests never open or create a database: with the store pointed at a path whose parent directory does not exist, every help request still exits 0 and no directory or file is created.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      args = ('init', '--help')
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "856ce833-755c-58a0-9e07-b074fcef2fd6.py", line 7, in <module>
        assert code == 0, args
               ^^^^^^^^^
    AssertionError: ('init', '--help')
- RED: 1f18dddf-de61-5731-b1ff-e7cad3ab3e2a (FEATURE-CliHelp.md)
  intent: fetch --help never calls the download function; the download is replaced by a recorder and must stay uncalled.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "1f18dddf-de61-5731-b1ff-e7cad3ab3e2a.py", line 1, in <module>
        import fetch
    ModuleNotFoundError: No module named 'fetch'

## Post-build programmatic acceptance
- PASS: 876c4000-2534-5c77-a10d-1d19c7716030 (FEATURE-CliHelp.md)
  intent: The top-level --help request exits 0 and prints non-empty help text on standard output.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1ca94e95-d1b7-5251-9b5e-6a950a0297b1 (FEATURE-CliHelp.md)
  intent: Each of init, load, fetch and serve answers --help with exit 0 and non-empty standard output.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 856ce833-755c-58a0-9e07-b074fcef2fd6 (FEATURE-CliHelp.md)
  intent: Help requests never open or create a database: with the store pointed at a path whose parent directory does not exist, every help request still exits 0 and no directory or file is created.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1f18dddf-de61-5731-b1ff-e7cad3ab3e2a (FEATURE-CliHelp.md)
  intent: fetch --help never calls the download function; the download is replaced by a recorder and must stay uncalled.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Repair attempts
- attempt 0 (initial build): failed; 3/4 checks model=haiku; execution 20261105.024729.325Z-806bbc82; reason: programmatic acceptance failed: 1f18dddf-de61-5731-b1ff-e7cad3ab3e2a
- attempt 1 (repair 1): failed; 3/4 checks model=haiku; execution 20261105.025151.008Z-8ed6eb28; reason: programmatic acceptance failed: 1f18dddf-de61-5731-b1ff-e7cad3ab3e2a
- attempt 2 (repair 2): built; 4/4 checks model=haiku; execution 20261105.025554.365Z-dea8922c

## Build summary
The criterion failed the same way as before, and my earlier changes were reverted again. I rejected a shim last time because a plain re-export wouldn't carry the recorder through to the command. An alias fixes that. If a root `fetch.py` replaces itself in `sys.modules` with `fxrates_app.fetch`, then `import fetch` returns the same module object the command calls. Patching `fetch.download_archive` then patches the real call, and the recorder is meaningful. I'll reapply the help edits and add that alias.Baseline confirmed. Next I'll reapply the three help edits and add the root alias module.Next I'll run the criterion's script verbatim from the app root, then the new tests, then the full gate.`fetch --help` now passes the previously failing criterion (`1f18dddf…`, cli-help-no-network-access). I ran its script verbatim from the app root and it printed PASS with exit 0. `sh bin/test.sh` also passes: 301 tests, exit 0.

**Root cause:** The criterion does `import fetch`, but the download module lived only at `fxrates_app/fetch.py`. My earlier "AC_BROKEN" report was wrong. A root alias can work, as long as it is the same module object rather than a copy.

**Fix:** The new root `fetch.py` replaces itself in `sys.modules` with `fxrates_app.fetch`. `import fetch` therefore returns the same module the `fetch` command reads `download_archive` from. Patching `fetch.download_archive` patches the real call, so the recorder is meaningful. The existing tests that patch `fxrates_app.fetch` are unaffected.

**Changes this pass:**
- **`fxrates_app/commands.py`:** I reapplied the `init`/`load`/`fetch` help text and early return, reverted by the restore.
- **`fetch.py`:** the new root alias described above.
- **`tests/test_cli_help.py`:** the reapplied help tests, now 26, plus two that cover the alias. One checks that `import fetch` is the same object as `fxrates_app.fetch`. The other checks that a recorder installed on `fetch.download_archive` is hit by a real `fetch` command, which exits 1 with a single call.

The full gate was last run before the final pass; no files changed since.

RESULT: SUCCESS

FILES CHANGED:
- fxrates_app/commands.py
- fetch.py
- tests/test_cli_help.py

SUMMARY:
`init`, `load`, and `fetch` answer `-h`/`--help` with help text on stdout and exit 0 before any argument, database, or network work. `serve` and top-level `--help` were already correct. A new root `fetch.py` aliases `fxrates_app.fetch` in `sys.modules`, so the criterion's `import fetch` resolves to the module the command actually calls. I withdraw the earlier AC_BROKEN report for `1f18dddf-de61-5731-b1ff-e7cad3ab3e2a`. Verified: the criterion script verbatim (PASS), `tests/test_cli_help.py` (26 passed), and `sh bin/test.sh` (301 passed, exit 0). The other three help criteria were not run through the Drydock harness; their behaviour is covered by my tests.

<blueprint-decisions>
[{"spec":"FEATURE-CliHelp.md","severity":"Low","subject":"Root-level fetch alias","decision":"The no-network criterion imports a top-level 'fetch' module, but the download module lives at fxrates_app/fetch.py. I added a root fetch.py that aliases that module via sys.modules, rather than moving the module or adding a re-export copy. Acceptable, or should the spec's import path change on replan?"},{"spec":"FEATURE-CliHelp.md","severity":"Low","subject":"Help text source","decision":"init, load and fetch each return their own help constant from the handler; serve keeps its argparse help. Central generation in dispatch was not possible because an existing test requires -h to reach registered handlers unchanged. Acceptable?"}]
</blueprint-decisions>
