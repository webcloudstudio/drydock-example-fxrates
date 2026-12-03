# Evidence: Block 10 · Service (block-10)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 14660
- execution id: 20261105.022301.157Z-df65f797

## Stories built
- A load that completes while the server runs is visible to the next request. (serve-visibility) [story]
- Return the latest publication at GET /rates/latest. (rates-latest) [story]
- Convert an amount at GET /convert using exact decimals rounded half to even. (convert-amount) [story]

## Acceptance tooling authorization
- FEATURE-LoadVisibility.md#30018c38-4099-542a-996d-ee6027787bf6: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadVisibility.md#30018c38-4099-542a-996d-ee6027787bf6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-LoadVisibility.md#30018c38-4099-542a-996d-ee6027787bf6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-LoadVisibility.md#025231e8-62f4-5913-8e9b-afb8debc2275: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-LoadVisibility.md#025231e8-62f4-5913-8e9b-afb8debc2275: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-LoadVisibility.md#025231e8-62f4-5913-8e9b-afb8debc2275: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#1f51d4b8-1aa7-5698-8e16-e5747d9bbafc: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#1f51d4b8-1aa7-5698-8e16-e5747d9bbafc: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#1f51d4b8-1aa7-5698-8e16-e5747d9bbafc: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#a7aa0283-44d5-5d95-9a42-90afdf9fe16b: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#a7aa0283-44d5-5d95-9a42-90afdf9fe16b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#a7aa0283-44d5-5d95-9a42-90afdf9fe16b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#3bde64f7-4941-51a7-9549-5ef8a61f6579: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#3bde64f7-4941-51a7-9549-5ef8a61f6579: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#3bde64f7-4941-51a7-9549-5ef8a61f6579: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#ba8c7df1-54f6-59bf-90f0-670eab69b52f: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#ba8c7df1-54f6-59bf-90f0-670eab69b52f: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesLatest.md#ba8c7df1-54f6-59bf-90f0-670eab69b52f: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#47e18f52-9861-5c10-a25d-c26a77a2e113: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#47e18f52-9861-5c10-a25d-c26a77a2e113: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#47e18f52-9861-5c10-a25d-c26a77a2e113: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#86c86421-9bf1-57da-9d06-69a620692c95: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#86c86421-9bf1-57da-9d06-69a620692c95: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#86c86421-9bf1-57da-9d06-69a620692c95: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#5297e721-c7d1-5a07-b629-344efce52044: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#5297e721-c7d1-5a07-b629-344efce52044: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#5297e721-c7d1-5a07-b629-344efce52044: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#2c2feba7-dd12-59e8-904c-9b5c44ee1a91: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#2c2feba7-dd12-59e8-904c-9b5c44ee1a91: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#2c2feba7-dd12-59e8-904c-9b5c44ee1a91: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#ccbce5ff-4f7c-5985-a5fc-7c505c465c85: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#ccbce5ff-4f7c-5985-a5fc-7c505c465c85: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#ccbce5ff-4f7c-5985-a5fc-7c505c465c85: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#fdff66f9-b569-51ae-9f05-eeb414595b3f: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#fdff66f9-b569-51ae-9f05-eeb414595b3f: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#fdff66f9-b569-51ae-9f05-eeb414595b3f: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#0641fcc4-f522-5ab5-8716-15a73430898f: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#0641fcc4-f522-5ab5-8716-15a73430898f: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Convert.md#0641fcc4-f522-5ab5-8716-15a73430898f: python-package=httpx2; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-LoadVisibility.md (SP 1594)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: fastapi_compact.md (SP 1122)
- implements: FEATURE-RatesLatest.md (SP 2060)
- implements: FEATURE-Convert.md (SP 4628)

## Build directory changes
- app_server/routes.py
- data/app.db-shm
- data/app.db-wal
- data/logs/test_2026-11-04_212500.log
- fxrates_app/convert.py
- fxrates_app/daily.py
- tests/test_app_factory.py
- tests/test_convert.py
- tests/test_load_visibility.py
- tests/test_rates_latest.py

## Pre-build acceptance observation
- GREEN (prepassed): 30018c38-4099-542a-996d-ee6027787bf6 (FEATURE-LoadVisibility.md)
  intent: Stats read before a load and after it differ by exactly the dates and rates in the loaded file, and loading the same file again changes nothing.
  return code: 0
- GREEN (prepassed): 025231e8-62f4-5913-8e9b-afb8debc2275 (FEATURE-LoadVisibility.md)
  intent: A currency introduced by a load shows up in the very next GET /currencies, and was absent before the load.
  return code: 0
- RED: 1f51d4b8-1aa7-5698-8e16-e5747d9bbafc (FEATURE-RatesLatest.md)
  intent: The route returns the newest publication with requested set to latest; the expected date is derived from the rows list_all returns, and the fixture adds a newer date than any real publication.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [422 Unprocessable Content]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1f51d4b8-1aa7-5698-8e16-e5747d9bbafc.py", line 24, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a7aa0283-44d5-5d95-9a42-90afdf9fe16b (FEATURE-RatesLatest.md)
  intent: The literal latest route is matched ahead of the parameterized date route, so the response is 200 and never the 422 a date validator would give for the word latest.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [422 Unprocessable Content]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a7aa0283-44d5-5d95-9a42-90afdf9fe16b.py", line 10, in <module>
        assert response.status_code != 422
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 3bde64f7-4941-51a7-9549-5ef8a61f6579 (FEATURE-RatesLatest.md)
  intent: A publication stored after an earlier request becomes the latest for the next request, since nothing is cached.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      one = <Response [422 Unprocessable Content]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3bde64f7-4941-51a7-9549-5ef8a61f6579.py", line 12, in <module>
        assert one.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ba8c7df1-54f6-59bf-90f0-670eab69b52f (FEATURE-RatesLatest.md)
  intent: An initialized store holding no rates answers 404 at the latest route; the scratch store is created through the product init command and nothing is loaded.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [422 Unprocessable Content]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ba8c7df1-54f6-59bf-90f0-670eab69b52f.py", line 12, in <module>
        assert response.status_code == 404
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 47e18f52-9861-5c10-a25d-c26a77a2e113 (FEATURE-Convert.md)
  intent: The rate and result follow the source formula; expectations are derived from the fixture rates with Decimal at high precision, rounding only at the output, and the request date falls after the publication so the effective date differs from the requested one.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "47e18f52-9861-5c10-a25d-c26a77a2e113.py", line 17, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 86c86421-9bf1-57da-9d06-69a620692c95 (FEATURE-Convert.md)
  intent: The result rounds half to even at two decimals; with both rates equal to one the result is the amount, and the amounts 0.125 and 0.135 are exact ties that round to different neighbours under half-even and half-up.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "86c86421-9bf1-57da-9d06-69a620692c95.py", line 17, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5297e721-c7d1-5a07-b629-344efce52044 (FEATURE-Convert.md)
  intent: EUR converts with an implicit rate of one in both directions; the expected rate and result come from the fixture rate with Decimal and half-even rounding.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      out = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5297e721-c7d1-5a07-b629-344efce52044.py", line 15, in <module>
        assert out.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 2c2feba7-dd12-59e8-904c-9b5c44ee1a91 (FEATURE-Convert.md)
  intent: Converting a currency to itself gives rate 1.000000 and the amount rounded half to even to two decimals, for a stored currency and for EUR.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2c2feba7-dd12-59e8-904c-9b5c44ee1a91.py", line 16, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ccbce5ff-4f7c-5985-a5fc-7c505c465c85 (FEATURE-Convert.md)
  intent: A zero amount gives result 0.00 with the same rate as a non-zero amount for the same currencies.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      nonzero = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ccbce5ff-4f7c-5985-a5fc-7c505c465c85.py", line 15, in <module>
        assert nonzero.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): fdff66f9-b569-51ae-9f05-eeb414595b3f (FEATURE-Convert.md)
  intent: A currency with no rate on the effective date, on either side, and a date before every publication each answer 404, never 422 or 200.
  return code: 0
- RED: 0641fcc4-f522-5ab5-8716-15a73430898f (FEATURE-Convert.md)
  intent: A missing required parameter, a malformed amount, and a malformed date each answer 422; the currencies are valid so only the validation rule can produce the status.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      route = '/convert'
      client = <starlette.testclient.TestClient object at 0x7395430860f0>
      good = {'from': 'ZZA', 'to': 'ZZB', 'amount': '1', 'date': '2994-07-09'}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0641fcc4-f522-5ab5-8716-15a73430898f.py", line 13, in <module>
        assert client.get(route, params=good).status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 30018c38-4099-542a-996d-ee6027787bf6 (FEATURE-LoadVisibility.md)
  intent: Stats read before a load and after it differ by exactly the dates and rates in the loaded file, and loading the same file again changes nothing.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 025231e8-62f4-5913-8e9b-afb8debc2275 (FEATURE-LoadVisibility.md)
  intent: A currency introduced by a load shows up in the very next GET /currencies, and was absent before the load.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1f51d4b8-1aa7-5698-8e16-e5747d9bbafc (FEATURE-RatesLatest.md)
  intent: The route returns the newest publication with requested set to latest; the expected date is derived from the rows list_all returns, and the fixture adds a newer date than any real publication.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a7aa0283-44d5-5d95-9a42-90afdf9fe16b (FEATURE-RatesLatest.md)
  intent: The literal latest route is matched ahead of the parameterized date route, so the response is 200 and never the 422 a date validator would give for the word latest.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 3bde64f7-4941-51a7-9549-5ef8a61f6579 (FEATURE-RatesLatest.md)
  intent: A publication stored after an earlier request becomes the latest for the next request, since nothing is cached.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ba8c7df1-54f6-59bf-90f0-670eab69b52f (FEATURE-RatesLatest.md)
  intent: An initialized store holding no rates answers 404 at the latest route; the scratch store is created through the product init command and nothing is loaded.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 47e18f52-9861-5c10-a25d-c26a77a2e113 (FEATURE-Convert.md)
  intent: The rate and result follow the source formula; expectations are derived from the fixture rates with Decimal at high precision, rounding only at the output, and the request date falls after the publication so the effective date differs from the requested one.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 86c86421-9bf1-57da-9d06-69a620692c95 (FEATURE-Convert.md)
  intent: The result rounds half to even at two decimals; with both rates equal to one the result is the amount, and the amounts 0.125 and 0.135 are exact ties that round to different neighbours under half-even and half-up.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5297e721-c7d1-5a07-b629-344efce52044 (FEATURE-Convert.md)
  intent: EUR converts with an implicit rate of one in both directions; the expected rate and result come from the fixture rate with Decimal and half-even rounding.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2c2feba7-dd12-59e8-904c-9b5c44ee1a91 (FEATURE-Convert.md)
  intent: Converting a currency to itself gives rate 1.000000 and the amount rounded half to even to two decimals, for a stored currency and for EUR.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ccbce5ff-4f7c-5985-a5fc-7c505c465c85 (FEATURE-Convert.md)
  intent: A zero amount gives result 0.00 with the same rate as a non-zero amount for the same currencies.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: fdff66f9-b569-51ae-9f05-eeb414595b3f (FEATURE-Convert.md)
  intent: A currency with no rate on the effective date, on either side, and a date before every publication each answer 404, never 422 or 200.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 0641fcc4-f522-5ab5-8716-15a73430898f (FEATURE-Convert.md)
  intent: A missing required parameter, a malformed amount, and a malformed date each answer 422; the currencies are valid so only the validation rule can produce the status.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by checking the build directory's current state and the existing files.The app already has most of the pieces. I'll read the HTTP layer, the services this block depends on, and the existing tests.Most of the stack already exists. `/rates/latest` and `/convert` are missing, and the per-request store is already in place for serve-visibility. Next I'll check the test conventions and the generated row shape.I have what I need. The plan:

- **`/rates/latest`**: add a `latest()` to `daily.py` that reuses the existing publication body, and register the route before `/rates/{date}`.
- **`/convert`**: add a `fxrates_app/convert.py` service that does the decimal arithmetic on top of `cross_rate`, plus a route.
- **serve-visibility**: the per-request store already satisfies this, so I'll add a test that proves it rather than change code.

I'll start with the service modules.Now the conversion service, the new routes, and the route registration order.Next, tests for the three stories. They read back through the HTTP interface, following the existing `test_http_routes.py` pattern.I made a path mistake. The first Write put `test_rates_latest.py` under `build/FxRates/tests/`, outside the authorized `application/` directory. I'll confirm that file is the one I just wrote, then remove it and recreate it in the correct location.

I also spotted a wrong expectation in `test_convert.py`: 12.345 is an exact tie, and half-to-even rounds it to 12.34, not 12.35.The stray file is the one I just wrote (`?? tests/test_rates_latest.py`, created at 21:23 by this session). I'll remove it and fix the tie expectation, then recreate the test file in the authorized directory.Now I'll recreate `test_rates_latest.py` in the authorized `application/tests/` directory.Next, the serve-visibility test. It loads through the real CLI and reads `/stats` and `/currencies` over HTTP, the same flow as the blueprint's acceptance check.Now I'll run the full project suite with the declared runner, `pytest -q`, inside `.venv`.267 pass. The one failure is an existing guard test that pins the set of documented endpoints to the ones declared before this block. This block legitimately adds `/rates/latest` and `/convert`, so the guard needs updating. I'll read it first.Now the full suite again, through the declared runner `sh bin/test.sh`, which the verification protocol requires.The declared runner passes: 268 tests, exit 0. Before reporting I'll confirm that only the intended files changed in the build directory.The three stories for block 10 are built and the project suite passes: 268 tests, exit 0, run through `sh bin/test.sh`.

- **serve-visibility**: the existing code already opens a fresh store per request, so no production change was needed. I added tests that load through the CLI and read `/stats` and `/currencies` back over HTTP on the same client.
- **rates-latest**: added `GET /rates/latest`, registered before `/rates/{date}`. It returns the newest publication with `"requested": "latest"`, and 404 on an empty store.
- **convert-amount**: added `GET /convert` with the service in the new `fxrates_app/convert.py`. Rates use `decimal`: `rate` is rounded half to even to six places, and `result` is computed from the stored rates and rounded half to even to two places.

Choices I made:
- `/convert` returns 404 for an unknown currency or a date before every publication, and 422 for a missing parameter, a malformed amount or a malformed date. These follow the spec.
- An existing guard test, `tests/test_app_factory.py`, pinned the documented endpoints to the set from earlier blocks. I added the two new paths to it, since this block declares them.

Mistake to flag: my first test file was written to `build/FxRates/tests/` instead of the authorized `application/tests/`. I deleted that stray file, confirmed it was mine, and recreated it in the correct place. No other path outside the authorized directory was touched.

I did not run `sh sources/run.sh`, because it is the terminal-story check and this block is not terminal. I also did not run the spec's acceptance blocks directly. My tests cover the same cases with the same expected values, and Drydock runs the declared checks itself.

Changed in the application directory:
- `app_server/routes.py`
- `fxrates_app/daily.py`
- `tests/test_app_factory.py`
- new: `fxrates_app/convert.py`
- new: `tests/test_convert.py`
- new: `tests/test_rates_latest.py`
- new: `tests/test_load_visibility.py`

RESULT: SUCCESS

FILES CHANGED:
- app_server/routes.py
- fxrates_app/daily.py
- fxrates_app/convert.py
- tests/test_app_factory.py
- tests/test_convert.py
- tests/test_rates_latest.py
- tests/test_load_visibility.py

SUMMARY:
Added GET /rates/latest (registered before /rates/{date}) and GET /convert with exact decimal half-to-even rounding and the specified 404/422 contract. serve-visibility is satisfied by the existing per-request store; covered by new tests that load via the CLI and re-read over HTTP. `sh bin/test.sh` exits 0 with 268 tests passing. The endpoint guard test was updated to include the two new declared paths.

BLOCKERS:
- none
