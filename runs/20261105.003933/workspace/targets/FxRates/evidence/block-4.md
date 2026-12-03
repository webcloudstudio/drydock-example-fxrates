# Evidence: Block 4 · Service (block-4)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 12392
- execution id: 20261105.012012.700Z-ed15dbe3

## Stories built
- Implement fxrates init to create missing tables and indexes and preserve existing data. (init-command) [story]
- Parse and fully validate an ECB history CSV before any write. (ecb-parser) [story]

## Acceptance tooling authorization
- FEATURE-EcbParser.md#0d9013d0-1ad9-539e-bbc5-d63fa851fe9d: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EcbParser.md#7ec414dc-4387-5868-ac8e-d695adc51188: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EcbParser.md#f818d77a-a3a7-567e-b0bc-64ec19e2d070: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EcbParser.md#c115cad7-6b9b-57b2-a966-8036272d05d3: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Init.md#65317994-4838-50e8-95dc-5a2b6c7f6e64: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Init.md#5edec6ea-c97f-5971-92dc-24099edaec6c: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Init.md#5f9e016b-59ef-548a-9138-7eccac40a253: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-Init.md (SP 1694)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: cli.md (SP 2689)
- implements: FEATURE-EcbParser.md (SP 2760)

## Build directory changes
- cli/__init__.py
- data/app.db-shm
- data/app.db-wal
- ecb/__init__.py
- ecb/parser.py
- fxrates_app/commands.py
- tests/test_ecb_parser.py
- tests/test_init_command.py

## Pre-build acceptance observation
- RED: 0d9013d0-1ad9-539e-bbc5-d63fa851fe9d (FEATURE-EcbParser.md)
  intent: Every non-N/A value becomes an entry with its published text kept verbatim, N/A produces no entry, and dates counts only dates with at least one rate. The expected entries are derived from the same rows that build the input.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "0d9013d0-1ad9-539e-bbc5-d63fa851fe9d.py", line 4, in <module>
        from ecb import parse_history
    ModuleNotFoundError: No module named 'ecb'
- RED: 7ec414dc-4387-5868-ac8e-d695adc51188 (FEATURE-EcbParser.md)
  intent: A valid header with no data rows is a valid file that yields no entries and zero dates.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "7ec414dc-4387-5868-ac8e-d695adc51188.py", line 4, in <module>
        from ecb import parse_history
    ModuleNotFoundError: No module named 'ecb'
- RED: f818d77a-a3a7-567e-b0bc-64ec19e2d070 (FEATURE-EcbParser.md)
  intent: Each rule violation rejects the whole file with RejectedFile: invalid header, wrong field count, malformed or impossible date, repeated date, and values that are not nonzero decimals. A valid first row never rescues a file with a bad later row.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "f818d77a-a3a7-567e-b0bc-64ec19e2d070.py", line 4, in <module>
        from ecb import RejectedFile, parse_history
    ModuleNotFoundError: No module named 'ecb'
- RED: c115cad7-6b9b-57b2-a966-8036272d05d3 (FEATURE-EcbParser.md)
  intent: The supplied January file parses to exactly the non-N/A cells of its own rows, with 22 dates and 176 rates per INSTRUCTIONS.md, and the supplied bad file is rejected as a whole.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c115cad7-6b9b-57b2-a966-8036272d05d3.py", line 4, in <module>
        from ecb import RejectedFile, parse_history
    ModuleNotFoundError: No module named 'ecb'
- RED: 65317994-4838-50e8-95dc-5a2b6c7f6e64 (FEATURE-Init.md)
  intent: Init on a missing store, including a missing parent directory, exits 0 with empty standard output and leaves a usable store file that accepts a rate round trip.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "65317994-4838-50e8-95dc-5a2b6c7f6e64.py", line 17, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: 5edec6ea-c97f-5971-92dc-24099edaec6c (FEATURE-Init.md)
  intent: A second init succeeds and every previously stored rate is unchanged, so init never drops or deletes data.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5edec6ea-c97f-5971-92dc-24099edaec6c.py", line 13, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- GREEN (prepassed): 5f9e016b-59ef-548a-9138-7eccac40a253 (FEATURE-Init.md)
  intent: Opening a store that was never initialized does not create the rates table, so a query against it fails; only init creates tables.
  return code: 0

## Post-build programmatic acceptance
- PASS: 0d9013d0-1ad9-539e-bbc5-d63fa851fe9d (FEATURE-EcbParser.md)
  intent: Every non-N/A value becomes an entry with its published text kept verbatim, N/A produces no entry, and dates counts only dates with at least one rate. The expected entries are derived from the same rows that build the input.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7ec414dc-4387-5868-ac8e-d695adc51188 (FEATURE-EcbParser.md)
  intent: A valid header with no data rows is a valid file that yields no entries and zero dates.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f818d77a-a3a7-567e-b0bc-64ec19e2d070 (FEATURE-EcbParser.md)
  intent: Each rule violation rejects the whole file with RejectedFile: invalid header, wrong field count, malformed or impossible date, repeated date, and values that are not nonzero decimals. A valid first row never rescues a file with a bad later row.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c115cad7-6b9b-57b2-a966-8036272d05d3 (FEATURE-EcbParser.md)
  intent: The supplied January file parses to exactly the non-N/A cells of its own rows, with 22 dates and 176 rates per INSTRUCTIONS.md, and the supplied bad file is rejected as a whole.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 65317994-4838-50e8-95dc-5a2b6c7f6e64 (FEATURE-Init.md)
  intent: Init on a missing store, including a missing parent directory, exits 0 with empty standard output and leaves a usable store file that accepts a rate round trip.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5edec6ea-c97f-5971-92dc-24099edaec6c (FEATURE-Init.md)
  intent: A second init succeeds and every previously stored rate is unchanged, so init never drops or deletes data.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f9e016b-59ef-548a-9138-7eccac40a253 (FEATURE-Init.md)
  intent: Opening a store that was never initialized does not create the rates table, so a query against it fails; only init creates tables.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the existing files.The `ecb` package doesn't exist yet, and there's already a `cli/` package with registry and commands. I'll read the existing code the init command depends on.The registry has no commands yet, so `init` must be registered. Next I'll read the persistence layer, the existing tests, and the ECB source headers.The acceptance criteria import `drydock_acceptance`, which lives in the store plugin directory. I'll check how that plugin is wired and what `_initialize_schema` does before writing anything.Two things to confirm before writing: how `open_driver` parses a DSN (so init can create the parent directory), and whether the driver creates missing parents itself.The SQLite driver already creates the parent directory on open, so init mainly needs the handler and registration. Before changing anything I'll record the baseline test result.Baseline is 67 passing tests. The store is provisioned per run, so I'll write the parser first, then init, then tests.Next, the `init` command handler and its registration.The `cli/__init__.py` edit needs a Read first, so I'll read it and then add the registration at the bottom of the module.Now the tests. The parser tests mirror the declared acceptance assertions and add the finer rule-by-rule cases. Each test reads back return values or exit codes, not stdout text.One test name is misleading, so I'll fix it before running anything.Next, the init tests. They run through `cli_runner` and read the store back through the public `open_database` interface.I left a meaningless line in the idempotence test. I'll replace it with a real seeded-then-repeated check.Now I'll run the full suite, including the new tests.All 120 tests pass. Drydock runs the declared acceptance assertions itself, so I'll also run those assertion bodies verbatim from outside the application tree, with the harness plugin on the path.All seven declared assertions pass. As a last check I'll run the real `fxrates` executable against a scratch store, then confirm the working tree holds only the intended changes.Both stories are implemented and verified: `fxrates init` (init-command) and the ECB history parser (ecb-parser). The full suite passes (120 tests, up from 67), and all seven declared acceptance assertions pass when run verbatim.

**What changed**
- `ecb/parser.py`, `ecb/__init__.py`: new `parse_history(text)` returning `History(entries, dates)`, plus `RejectedFile`. It validates the whole text before returning, keeps rate text verbatim, and uses `Decimal` only for the zero check.
- `fxrates_app/commands.py`: the `init` handler calls `initialize_database(database_dsn())`, closes the result, prints nothing, and returns 0. Store failures become an operational error (exit 1); extra arguments are a usage error (exit 2).
- `cli/__init__.py`: registers the application commands at import, so both `main` and `cli_runner` see `init`.
- `tests/test_ecb_parser.py`, `tests/test_init_command.py`: new tests. They read results back through the public interface (return values, exit codes, stored rows).

**Verification run**
- `pytest -q`: 120 passed.
- The seven acceptance assertions (init-creates-store, init-repeat-preserves, open-does-not-initialize, parse-valid-verbatim, parse-header-only, parse-rejects-invalid, parse-supplied-files): all pass.
- `./fxrates init` against a scratch store: exit 0, then exit 0 on a repeat; `./fxrates init extra`: exit 2.
- I did not run `sources/run.sh` (outside this block's scope) and did not commit.

**Choices I made**
- Registration lives in `cli/__init__.py` because the registry must be populated before `main` parses and `cli_runner` imports that module. It means the CLI package imports `fxrates_app.commands`.
- The parser also rejects a header that repeats a currency code. The spec didn't cover this, and a repeat would produce duplicate `(date, currency)` entries that break the store's unique key.
- A data row's trailing empty field is ignored without being checked. Only the field count is enforced.

**Not verified**
- That `init` creates the two indexes. Checking that would mean opening the SQLite file outside the shipped persistence library, which the guardrails forbid. The schema script is the only source of the indexes, and the store operations work against it.

BLOCKERS: none.

<blueprint-decisions>
[{"spec":"FEATURE-EcbParser.md","severity":"Low","subject":"Duplicate currency code in header","decision":"The spec did not address a header that repeats a currency code. I reject the file, because the repeat would produce duplicate (date, currency) entries that violate the store's unique key. Is that acceptable?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- cli/__init__.py
- ecb/__init__.py
- ecb/parser.py
- fxrates_app/commands.py
- tests/test_ecb_parser.py
- tests/test_init_command.py

SUMMARY:
Implemented `fxrates init` (create missing tables and indexes via `persistence.initialize_database`, preserve data, silent on success, exit 0; extra arguments are a usage error with exit 2; store failures exit 1) and `ecb.parse_history` (full-text validation before any return, verbatim rate text, `RejectedFile` for every rule violation, `History(entries, dates)` result). The suite passes at 120 tests, and the seven declared acceptance assertions pass when run verbatim. Index creation is not directly verified, because checking it requires a driver outside the persistence library.

BLOCKERS:
- none
