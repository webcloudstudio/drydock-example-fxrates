# Evidence: Block 15 · Feature (block-15)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 4912
- execution id: 20261105.031649.980Z-126fb11c

## Stories built
- Terminal gate: the supplied grader passes against the completed application. (verification) [story]

## Acceptance tooling authorization
- VERIFICATION.md#24ee004a-4897-5c2d-a097-50160e595f0a: executable=sh; scope=test; authorization=existing Target environment
- VERIFICATION.md#24ee004a-4897-5c2d-a097-50160e595f0a: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: VERIFICATION.md (SP 751)
- stack: common_compact.md (SP 1653)

## Build directory changes
- data/app.db-shm
- data/app.db-wal

## Pre-build acceptance observation
- GREEN (prepassed): 24ee004a-4897-5c2d-a097-50160e595f0a (VERIFICATION.md)
  intent: The completed application makes the supplied grader sources/run.sh exit 0, meaning all of its checks pass.
  return code: 0
  stdout:
    PASS A1: fxrates init
    PASS A2: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_2025-01.csv
    PASS A3: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_2025-01.csv
    PASS A4: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_bad.csv
    PASS A5: fxrates load /tmp/tmp.GO4Et7zK0c/no-such-file.csv
    PASS U1: fxrates 
    PASS U2: fxrates frobnicate
    PASS U3: fxrates load
    PASS U4: fxrates serve --port notaport
    PASS H1: GET /health
    PASS H2: GET /stats
    PASS H3: GET /currencies
    PASS H4: GET /rates/2025-01-17
    PASS H5: GET /rates/2025-01-18
    PASS H6: GET /rates/2024-12-31
    PASS H7: GET /rates/2025-13-01
    PASS H8: GET /rates/latest
    PASS H9: GET /convert?from=USD&to=GBP&amount=100&date=2025-01-17
    PASS H10: GET /convert?from=EUR&to=JPY&amount=250.25&date=2025-01-05
    PASS H11: GET /convert?from=GBP&to=EUR&amount=1000
    PASS H12: GET /convert?from=SEK&to=CNY&amount=12345.67&date=2025-01-20
    PASS H13: GET /convert?from=USD&to=XXX&amount=1
    PASS H14: GET /convert?from=USD&to=GBP
    PASS H15: GET /convert?from=USD&to=GBP&amount=abc
    PASS H16: GET /convert?from=USD&to=GBP&amount=10&date=2024-12-01
    PASS H17: GET /history/USD?start=2025-01-20&end=2025-01-24
    PASS H18: GET /history/CHF?start=2025-01-27
    PASS H19: GET /history/HRK
    PASS H20: GET /history/USD?start=2025-02-01
    PASS H21: GET /history/GBP?start=2025-01-31-x
    PASS L1: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_2025-02-03_04.csv
    PASS L2: GET /stats
    PASS L3: GET /rates/latest
    PASS L4: GET /rates/2025-02-01
    PASS L5: GET /history/AUD?start=2025-01-30
    FxRates: 35 passed, 0 failed (of 35)

## Post-build programmatic acceptance
- PASS: 24ee004a-4897-5c2d-a097-50160e595f0a (VERIFICATION.md)
  intent: The completed application makes the supplied grader sources/run.sh exit 0, meaning all of its checks pass.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    PASS A1: fxrates init
    PASS A2: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_2025-01.csv
    PASS A3: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_2025-01.csv
    PASS A4: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_bad.csv
    PASS A5: fxrates load /tmp/tmp.9xEkHb4FSw/no-such-file.csv
    PASS U1: fxrates 
    PASS U2: fxrates frobnicate
    PASS U3: fxrates load
    PASS U4: fxrates serve --port notaport
    PASS H1: GET /health
    PASS H2: GET /stats
    PASS H3: GET /currencies
    PASS H4: GET /rates/2025-01-17
    PASS H5: GET /rates/2025-01-18
    PASS H6: GET /rates/2024-12-31
    PASS H7: GET /rates/2025-13-01
    PASS H8: GET /rates/latest
    PASS H9: GET /convert?from=USD&to=GBP&amount=100&date=2025-01-17
    PASS H10: GET /convert?from=EUR&to=JPY&amount=250.25&date=2025-01-05
    PASS H11: GET /convert?from=GBP&to=EUR&amount=1000
    PASS H12: GET /convert?from=SEK&to=CNY&amount=12345.67&date=2025-01-20
    PASS H13: GET /convert?from=USD&to=XXX&amount=1
    PASS H14: GET /convert?from=USD&to=GBP
    PASS H15: GET /convert?from=USD&to=GBP&amount=abc
    PASS H16: GET /convert?from=USD&to=GBP&amount=10&date=2024-12-01
    PASS H17: GET /history/USD?start=2025-01-20&end=2025-01-24
    PASS H18: GET /history/CHF?start=2025-01-27
    PASS H19: GET /history/HRK
    PASS H20: GET /history/USD?start=2025-02-01
    PASS H21: GET /history/GBP?start=2025-01-31-x
    PASS L1: fxrates load /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/sources/eurofxref-hist_2025-02-03_04.csv
    PASS L2: GET /stats
    PASS L3: GET /rates/latest
    PASS L4: GET /rates/2025-02-01
    PASS L5: GET /history/AUD?start=2025-01-30
    FxRates: 35 passed, 0 failed (of 35)

## Build summary
Application code is already in place from earlier blocks. The step is verification: run the unfiltered grader and see where it stands.The supplied grader passes against the completed application: all 35 checks passed and it exited 0. This was a verification-only step, so I made no changes.

RESULT: SUCCESS

FILES CHANGED:
- (none)

SUMMARY:
Ran the unfiltered `sh sources/run.sh` from the application root once, as the terminal gate specifies. Its full output was printed above. Result: `FxRates: 35 passed, 0 failed (of 35)`, exit status 0. The grader was not modified, filtered, or substituted, and no application code was touched. The `.drydock-tests/` directory was already untracked before this step and I left it alone.

BLOCKERS:
- None
