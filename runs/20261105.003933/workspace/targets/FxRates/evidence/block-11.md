# Evidence: Block 11 · Service (block-11)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 7822
- execution id: 20261105.023108.929Z-ca0ba22b

## Stories built
- Convert on the latest publication when no date is given. (convert-latest) [story]

## Acceptance tooling authorization
- FEATURE-ConvertLatest.md#777119c1-9026-5047-9073-d24e4944f150: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-ConvertLatest.md#777119c1-9026-5047-9073-d24e4944f150: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-ConvertLatest.md#bbd5bed8-c9f2-5873-97b3-3770b8881f57: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-ConvertLatest.md#bbd5bed8-c9f2-5873-97b3-3770b8881f57: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-ConvertLatest.md#fe99b625-2890-5744-a9ff-3bede081f5b3: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-ConvertLatest.md#fe99b625-2890-5744-a9ff-3bede081f5b3: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-ConvertLatest.md (SP 1868)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: fastapi_compact.md (SP 1122)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- data/logs/test_2026-11-04_213306.log
- tests/test_convert_latest.py

## Pre-build acceptance observation
- GREEN (prepassed): 777119c1-9026-5047-9073-d24e4944f150 (FEATURE-ConvertLatest.md)
  intent: Without a date, /convert reports the latest stored publication date and computes rate and result from that date's stored rates; the far-future fixture date makes it the latest, and the expectation is derived from the seeded inputs with Decimal.
  return code: 0
- GREEN (prepassed): bbd5bed8-c9f2-5873-97b3-3770b8881f57 (FEATURE-ConvertLatest.md)
  intent: Converting from EUR without a date uses the implicit rate 1 on the latest publication date; the expectation is derived from the seeded rate with Decimal.
  return code: 0
- GREEN (prepassed): fe99b625-2890-5744-a9ff-3bede081f5b3 (FEATURE-ConvertLatest.md)
  intent: Omitting the date does not relax parameter validation: a missing amount and a malformed amount both give 422.
  return code: 0

## Post-build programmatic acceptance
- PASS: 777119c1-9026-5047-9073-d24e4944f150 (FEATURE-ConvertLatest.md)
  intent: Without a date, /convert reports the latest stored publication date and computes rate and result from that date's stored rates; the far-future fixture date makes it the latest, and the expectation is derived from the seeded inputs with Decimal.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bbd5bed8-c9f2-5873-97b3-3770b8881f57 (FEATURE-ConvertLatest.md)
  intent: Converting from EUR without a date uses the implicit rate 1 on the latest publication date; the expectation is derived from the seeded rate with Decimal.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: fe99b625-2890-5744-a9ff-3bede081f5b3 (FEATURE-ConvertLatest.md)
  intent: Omitting the date does not relax parameter validation: a missing amount and a malformed amount both give 422.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The convert logic already handles a missing date. The remaining work is the tests for this story. I'll check the existing convert tests and fixtures so the new ones match.Most of the story's behavior is already covered in `tests/test_convert.py`. I'll run the current suite to get a baseline before adding anything.Baseline is green: 268 passed. The story's behavior is already in place, so I'll add a focused test file for the no-date path. It covers the three declared acceptance cases plus the gaps I found: a currency missing on the latest date, and seeing a newer publication without restarting.Convert on the latest publication is done. The no-date path was already implemented in `fxrates_app/convert.py` and `app_server/routes.py`, so this step only adds tests.

I added `tests/test_convert_latest.py` with six tests. They cover:
- The response `date` is the latest stored date, and rate and result come from that date's rates.
- The rate is taken from the latest date only, not an earlier one.
- A `from=EUR` request with no date uses an implicit rate of 1.
- A non-EUR currency with no rate on the latest date gives 404.
- A publication stored after an earlier request is picked up by the next request.
- A missing or malformed `amount` with no date gives 422.

The empty-store 404 without a date was already covered in `tests/test_convert.py`, so I did not duplicate it.

Checks run in this build directory:
- `python -m pytest -q` before the change: 268 passed.
- `python -m pytest -q tests/test_convert_latest.py tests/test_convert.py`: 31 passed.
- `python -m pytest -q` after the change: 275 passed.
- `sh bin/test.sh`: exit 0.

I did not paste the three acceptance-criterion blocks from the spec into the harness directly. I wrote the tests to check the same behavior, using isolated stores under `tmp_path`. Drydock runs the declared criteria itself.

FILES CHANGED:
- tests/test_convert_latest.py

RESULT: SUCCESS

SUMMARY:
The convert-latest behavior was already implemented, so I added tests only. The new file covers the latest-date response, the EUR leg, the 404 on a missing latest-date rate, freshness across requests, and 422 validation without a date. The full suite passes (275) and `bin/test.sh` exits 0. Nothing was committed.
