# Evidence: Block 8 · Service (block-8)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 19291
- execution id: 20261105.014414.039Z-42b72c8b

## Stories built
- Implement fxrates fetch to download the ECB zip, extract the CSV, and load it as load does. (fetch-download) [story]
- Resolve a requested date to the latest publication on or before it. (effective-date) [story]
- Answer GET /health. (health) [story]
- List stored currencies at GET /currencies. (currencies) [story]
- Report store statistics at GET /stats. (stats) [story]
- Summarize a currency's history at GET /history/{code}. (history-summary) [story]

## Acceptance tooling authorization
- FEATURE-Fetch.md#9926dd62-7a72-5495-95a8-dca139cb35ea: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Fetch.md#0302c633-93dd-5e54-bd66-40b0ce8ea37b: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Fetch.md#828753ee-2694-5e44-bbbf-c80a26071c13: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#321be74d-f321-5fc7-97d5-ea625aae44c2: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#321be74d-f321-5fc7-97d5-ea625aae44c2: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#321be74d-f321-5fc7-97d5-ea625aae44c2: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#7a226434-3a7e-5229-9977-5bc7f50c4065: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#7a226434-3a7e-5229-9977-5bc7f50c4065: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#7a226434-3a7e-5229-9977-5bc7f50c4065: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#6592ed7e-2848-5fea-a448-cd3500e6a2c3: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#6592ed7e-2848-5fea-a448-cd3500e6a2c3: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Stats.md#6592ed7e-2848-5fea-a448-cd3500e6a2c3: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Health.md#754f3daa-ae43-5f55-b2cc-b37d6a6edcfb: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Health.md#754f3daa-ae43-5f55-b2cc-b37d6a6edcfb: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Health.md#754f3daa-ae43-5f55-b2cc-b37d6a6edcfb: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Health.md#5b44cf41-f7c7-57d1-8153-503e5ea1ccd9: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Health.md#5b44cf41-f7c7-57d1-8153-503e5ea1ccd9: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Health.md#5b44cf41-f7c7-57d1-8153-503e5ea1ccd9: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-History.md#c76d66e3-89c8-5104-b630-4265f6db94a0: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-History.md#c76d66e3-89c8-5104-b630-4265f6db94a0: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-History.md#368c35a9-1a5d-59d6-b460-d22ab196b8f7: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-History.md#368c35a9-1a5d-59d6-b460-d22ab196b8f7: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-History.md#361f41d8-2736-5a03-8849-df81e066f4c5: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-History.md#361f41d8-2736-5a03-8849-df81e066f4c5: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-History.md#24512257-a714-5807-8141-f9d7c07acd5c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-History.md#24512257-a714-5807-8141-f9d7c07acd5c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#78c5d221-029f-5e90-9139-1db81d5b89c6: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#78c5d221-029f-5e90-9139-1db81d5b89c6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#78c5d221-029f-5e90-9139-1db81d5b89c6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#363b00af-9b7d-5239-b080-bf2233dda059: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#363b00af-9b7d-5239-b080-bf2233dda059: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#363b00af-9b7d-5239-b080-bf2233dda059: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#5ac169bb-e565-5e61-90fb-450025ab689b: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#5ac169bb-e565-5e61-90fb-450025ab689b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-Currencies.md#5ac169bb-e565-5e61-90fb-450025ab689b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-EffectiveDate.md#e3079616-5f2c-5338-82c3-59c3e459a7ad: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EffectiveDate.md#860c2861-8317-5ea9-af1b-e7d1963db075: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EffectiveDate.md#41b6f3c9-dedd-55fb-b732-c2de3dc0d05e: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EffectiveDate.md#ab8e5bbb-c76a-5512-b1c9-c1c4db3d1fe0: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-Fetch.md (SP 1620)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: cli.md (SP 2689)
- implements: FEATURE-EffectiveDate.md (SP 1825)
- implements: FEATURE-Health.md (SP 797)
- stack: fastapi_compact.md (SP 1122)
- implements: FEATURE-Currencies.md (SP 1457)
- implements: FEATURE-Stats.md (SP 1682)
- implements: FEATURE-History.md (SP 2597)

## Build directory changes
- app_server/main.py
- app_server/routes.py
- data/app.db-shm
- data/app.db-wal
- data/logs/test_2026-11-04_204432.log
- data/logs/test_2026-11-04_204653.log
- data/logs/test_2026-11-04_204753.log
- fxrates_app/commands.py
- fxrates_app/effective.py
- fxrates_app/fetch.py
- fxrates_app/summary.py
- tests/test_app_factory.py
- tests/test_effective_date.py
- tests/test_fetch_command.py
- tests/test_http_routes.py

## Pre-build acceptance observation
- RED: 9926dd62-7a72-5495-95a8-dca139cb35ea (FEATURE-Fetch.md)
  intent: With the download replaced by a stub returning an in-memory zip, fetch loads the CSV, prints the counts derived from the fixture, and stores the rates as published text. No network is used.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      p = 'fetch'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9926dd62-7a72-5495-95a8-dca139cb35ea.py", line 24, in <module>
        with mock.patch("fxrates_app.fetch.download_archive", return_value=payload):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/.drydock/claude-home/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/unittest/mock.py", line 1451, in __enter__
        self.target = self.getter()
                      ^^^^^^^^^^^^^
      File "/home/barlo/.drydock/claude-home/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pkgutil.py", line 528, in resolve_name
        result = getattr(result, p)
                 ^^^^^^^^^^^^^^^^^^
    AttributeError: module 'fxrates_app' has no attribute 'fetch'
- RED: 0302c633-93dd-5e54-bd66-40b0ce8ea37b (FEATURE-Fetch.md)
  intent: Fetch calls the replaceable download function exactly once and performs no other download.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      p = 'fetch'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0302c633-93dd-5e54-bd66-40b0ce8ea37b.py", line 14, in <module>
        with mock.patch("fxrates_app.fetch.download_archive", return_value=zbuf.getvalue()) as stub:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/.drydock/claude-home/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/unittest/mock.py", line 1451, in __enter__
        self.target = self.getter()
                      ^^^^^^^^^^^^^
      File "/home/barlo/.drydock/claude-home/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pkgutil.py", line 528, in resolve_name
        result = getattr(result, p)
                 ^^^^^^^^^^^^^^^^^^
    AttributeError: module 'fxrates_app' has no attribute 'fetch'
- RED: 828753ee-2694-5e44-bbbf-c80a26071c13 (FEATURE-Fetch.md)
  intent: Fetch takes no arguments, so an extra argument is a usage error that exits 2 with nothing on stdout, without calling the download.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      p = 'fetch'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "828753ee-2694-5e44-bbbf-c80a26071c13.py", line 4, in <module>
        with mock.patch("fxrates_app.fetch.download_archive") as stub:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/.drydock/claude-home/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/unittest/mock.py", line 1451, in __enter__
        self.target = self.getter()
                      ^^^^^^^^^^^^^
      File "/home/barlo/.drydock/claude-home/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pkgutil.py", line 528, in resolve_name
        result = getattr(result, p)
                 ^^^^^^^^^^^^^^^^^^
    AttributeError: module 'fxrates_app' has no attribute 'fetch'
- RED: 321be74d-f321-5fc7-97d5-ea625aae44c2 (FEATURE-Stats.md)
  intent: After seeding two new dates with three rates, GET /stats grows by exactly two dates and three rates, and first and last bound the seeded dates; counts are compared against a read taken before setup.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "321be74d-f321-5fc7-97d5-ea625aae44c2.py", line 13, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7a226434-3a7e-5229-9977-5bc7f50c4065 (FEATURE-Stats.md)
  intent: The stats values equal the figures derived from every row the repository lists, so they come from the store and not from constants.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7a226434-3a7e-5229-9977-5bc7f50c4065.py", line 14, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 6592ed7e-2848-5fea-a448-cd3500e6a2c3 (FEATURE-Stats.md)
  intent: On an initialized store holding no rates, stats reports zero counts and null first and last dates.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6592ed7e-2848-5fea-a448-cd3500e6a2c3.py", line 11, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 754f3daa-ae43-5f55-b2cc-b37d6a6edcfb (FEATURE-Health.md)
  intent: GET /health answers 200 with a JSON body whose status is ok, read back as parsed JSON.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "754f3daa-ae43-5f55-b2cc-b37d6a6edcfb.py", line 5, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5b44cf41-f7c7-57d1-8153-503e5ea1ccd9 (FEATURE-Health.md)
  intent: Health does not open the store, so it answers 200 even when DATABASE_URL names a database that does not exist.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5b44cf41-f7c7-57d1-8153-503e5ea1ccd9.py", line 7, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c76d66e3-89c8-5104-b630-4265f6db94a0 (FEATURE-History.md)
  intent: Without bounds the history lists every stored point of the currency ascending, with min and max taken by value but returned as stored text and the mean computed exactly; the seed rates differ in text form so value order differs from text order.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c76d66e3-89c8-5104-b630-4265f6db94a0.py", line 20, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 368c35a9-1a5d-59d6-b460-d22ab196b8f7 (FEATURE-History.md)
  intent: start and end are inclusive and each can be given alone; the expected points are filtered from the seeded inputs by the same comparison.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      both = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "368c35a9-1a5d-59d6-b460-d22ab196b8f7.py", line 21, in <module>
        assert both.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 361f41d8-2736-5a03-8849-df81e066f4c5 (FEATURE-History.md)
  intent: The mean is rounded half to even to six decimals from the exact value; two seeded rates whose mean ends in a tie at the seventh decimal exercise the half-even rule, and the expectation is derived with Decimal.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "361f41d8-2736-5a03-8849-df81e066f4c5.py", line 14, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 24512257-a714-5807-8141-f9d7c07acd5c (FEATURE-History.md)
  intent: A malformed start, a malformed end, and a well-formed date that is not a real calendar day each give 422.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x765da25d0110>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "24512257-a714-5807-8141-f9d7c07acd5c.py", line 4, in <module>
        assert client.get("/history/USD", params={"start": "2025-01-31-x"}).status_code == 422
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 78c5d221-029f-5e90-9139-1db81d5b89c6 (FEATURE-Currencies.md)
  intent: Seeded currencies appear in the response exactly once and the whole list is ascending and duplicate free, with base EUR.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "78c5d221-029f-5e90-9139-1db81d5b89c6.py", line 16, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 363b00af-9b7d-5239-b080-bf2233dda059 (FEATURE-Currencies.md)
  intent: The listed currencies equal the sorted distinct currencies derived from every stored row, so the list comes from the store.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "363b00af-9b7d-5239-b080-bf2233dda059.py", line 13, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5ac169bb-e565-5e61-90fb-450025ab689b (FEATURE-Currencies.md)
  intent: On an initialized store with no rates the currency list is empty and the base is still EUR.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5ac169bb-e565-5e61-90fb-450025ab689b.py", line 11, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e3079616-5f2c-5338-82c3-59c3e459a7ad (FEATURE-EffectiveDate.md)
  intent: A requested date resolves to the latest stored publication on or before it; the fixture has a gap between two publications so a weekend-style request falls back, an exact hit returns itself, and a later request returns the newest.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "e3079616-5f2c-5338-82c3-59c3e459a7ad.py", line 2, in <module>
        from fxrates_app.effective import effective_date
    ModuleNotFoundError: No module named 'fxrates_app.effective'
- RED: 860c2861-8317-5ea9-af1b-e7d1963db075 (FEATURE-EffectiveDate.md)
  intent: A requested date earlier than every stored publication resolves to None, which callers map to 404.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "860c2861-8317-5ea9-af1b-e7d1963db075.py", line 2, in <module>
        from fxrates_app.effective import effective_date
    ModuleNotFoundError: No module named 'fxrates_app.effective'
- RED: 41b6f3c9-dedd-55fb-b732-c2de3dc0d05e (FEATURE-EffectiveDate.md)
  intent: With no upper bound the function returns the maximum stored date, derived here from the rows list_all returns, after a newer publication is added.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "41b6f3c9-dedd-55fb-b732-c2de3dc0d05e.py", line 2, in <module>
        from fxrates_app.effective import effective_date
    ModuleNotFoundError: No module named 'fxrates_app.effective'
- RED: ab8e5bbb-c76a-5512-b1c9-c1c4db3d1fe0 (FEATURE-EffectiveDate.md)
  intent: The function reads the repository on every call, so a publication stored after an earlier call is visible to the next call.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "ab8e5bbb-c76a-5512-b1c9-c1c4db3d1fe0.py", line 2, in <module>
        from fxrates_app.effective import effective_date
    ModuleNotFoundError: No module named 'fxrates_app.effective'

## Post-build programmatic acceptance
- PASS: 9926dd62-7a72-5495-95a8-dca139cb35ea (FEATURE-Fetch.md)
  intent: With the download replaced by a stub returning an in-memory zip, fetch loads the CSV, prints the counts derived from the fixture, and stores the rates as published text. No network is used.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 0302c633-93dd-5e54-bd66-40b0ce8ea37b (FEATURE-Fetch.md)
  intent: Fetch calls the replaceable download function exactly once and performs no other download.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 828753ee-2694-5e44-bbbf-c80a26071c13 (FEATURE-Fetch.md)
  intent: Fetch takes no arguments, so an extra argument is a usage error that exits 2 with nothing on stdout, without calling the download.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 321be74d-f321-5fc7-97d5-ea625aae44c2 (FEATURE-Stats.md)
  intent: After seeding two new dates with three rates, GET /stats grows by exactly two dates and three rates, and first and last bound the seeded dates; counts are compared against a read taken before setup.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7a226434-3a7e-5229-9977-5bc7f50c4065 (FEATURE-Stats.md)
  intent: The stats values equal the figures derived from every row the repository lists, so they come from the store and not from constants.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 6592ed7e-2848-5fea-a448-cd3500e6a2c3 (FEATURE-Stats.md)
  intent: On an initialized store holding no rates, stats reports zero counts and null first and last dates.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 754f3daa-ae43-5f55-b2cc-b37d6a6edcfb (FEATURE-Health.md)
  intent: GET /health answers 200 with a JSON body whose status is ok, read back as parsed JSON.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5b44cf41-f7c7-57d1-8153-503e5ea1ccd9 (FEATURE-Health.md)
  intent: Health does not open the store, so it answers 200 even when DATABASE_URL names a database that does not exist.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c76d66e3-89c8-5104-b630-4265f6db94a0 (FEATURE-History.md)
  intent: Without bounds the history lists every stored point of the currency ascending, with min and max taken by value but returned as stored text and the mean computed exactly; the seed rates differ in text form so value order differs from text order.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 368c35a9-1a5d-59d6-b460-d22ab196b8f7 (FEATURE-History.md)
  intent: start and end are inclusive and each can be given alone; the expected points are filtered from the seeded inputs by the same comparison.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 361f41d8-2736-5a03-8849-df81e066f4c5 (FEATURE-History.md)
  intent: The mean is rounded half to even to six decimals from the exact value; two seeded rates whose mean ends in a tie at the seventh decimal exercise the half-even rule, and the expectation is derived with Decimal.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 24512257-a714-5807-8141-f9d7c07acd5c (FEATURE-History.md)
  intent: A malformed start, a malformed end, and a well-formed date that is not a real calendar day each give 422.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 78c5d221-029f-5e90-9139-1db81d5b89c6 (FEATURE-Currencies.md)
  intent: Seeded currencies appear in the response exactly once and the whole list is ascending and duplicate free, with base EUR.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 363b00af-9b7d-5239-b080-bf2233dda059 (FEATURE-Currencies.md)
  intent: The listed currencies equal the sorted distinct currencies derived from every stored row, so the list comes from the store.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5ac169bb-e565-5e61-90fb-450025ab689b (FEATURE-Currencies.md)
  intent: On an initialized store with no rates the currency list is empty and the base is still EUR.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e3079616-5f2c-5338-82c3-59c3e459a7ad (FEATURE-EffectiveDate.md)
  intent: A requested date resolves to the latest stored publication on or before it; the fixture has a gap between two publications so a weekend-style request falls back, an exact hit returns itself, and a later request returns the newest.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 860c2861-8317-5ea9-af1b-e7d1963db075 (FEATURE-EffectiveDate.md)
  intent: A requested date earlier than every stored publication resolves to None, which callers map to 404.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 41b6f3c9-dedd-55fb-b732-c2de3dc0d05e (FEATURE-EffectiveDate.md)
  intent: With no upper bound the function returns the maximum stored date, derived here from the rows list_all returns, after a newer publication is added.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ab8e5bbb-c76a-5512-b1c9-c1c4db3d1fe0 (FEATURE-EffectiveDate.md)
  intent: The function reads the repository on every call, so a publication stored after an earlier call is visible to the next call.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory to see what already exists.Much of the application already exists from earlier blocks. I'll read the relevant modules to see what's in place.The persistence output was truncated. I'll pull the parts I need: the repository operations, the test fixtures, and the test script.The repository surface is generated in `persistence/schema.py`. I'll check its rates methods and get a baseline test run.Baseline is green: 154 tests pass. Next I'll check the generated method signatures and row shapes I'll be calling.The generated `list_by_currency` takes optional bounds, and the row types are dataclasses. Before writing tests, I'll check how existing tests isolate the store so mine follow the same pattern.I have what I need. The existing `test_app_factory.py` asserts that no endpoint exists yet, which this block necessarily changes, so I'll update that one assertion and report it.

Plan:
- `fxrates_app/fetch.py`: `download_archive()` (the only network code) plus zip extraction.
- `fxrates_app/commands.py`: a `fetch` handler that reuses `load_csv_text`.
- `fxrates_app/effective.py` and `fxrates_app/summary.py`: framework-free services.
- `app_server/routes.py`: the four routes plus `/health`, wired into `create_app`.

I'll start with the fetch module.Next, I'll wire the `fetch` command into the existing command module. The edit tool needs a Read of each file first.Now the routes module, which keeps FastAPI at the HTTP boundary and delegates to the services.Next are the tests. Each one uses its own store under `tmp_path`, acts through the public interface, and reads state back. I'll start with the fetch tests, which stub the download and never open a connection.I wrote two tests sloppily: a leftover unused variable in the non-UTF-8 test, and a muddled pipeline-equivalence test. I'll fix both before running anything.Next, the `effective_date` tests, covering the boundary cases the spec names.Last, the HTTP route tests. These cover health with no store, the currency and stats read-backs, history summaries, the mean rule, and 422 validation.I caught an error in my own expected value: `1.10` is smaller than `1.2`, so the minimum in that test is `"1.10"`, not `"1.2"`. I'll correct it, then update the outdated factory assertion.With the code and tests written, I'll run the full suite through the project's declared test command.Two real problems. History with no bounds, or with only one bound, returns nothing, which points to how the generated `list_by_currency` treats `None` parameters. I also need to see why the factory test fails. I'll look at the repository's list implementation and that failure.The predicate builder comparison is the likely cause: a `None` bound probably gets bound as a parameter and compared to NULL. I'll confirm how the method assembles its keyword inputs before changing the call.Confirmed: the method passes every keyword through, so a `None` bound becomes a `date >= NULL` comparison. The fix is to pass only the bounds that are set, with no sentinel dates. For the factory test, an unnamed `''` route appeared, so I'll check which route type that is.FastAPI 0.162 wraps included routers in an `_IncludedRouter` object that has no `path`, so the test's route walk misses them. The OpenAPI document is the more reliable oracle for registered endpoints, so I'll assert against that and tighten the check to exact equality.Re-running the full suite:All 195 tests pass. The blueprint's declared acceptance assertions are the step's Definition of Done, so I'll also run them as written. I'll extract them read-only from the blueprint files into a scratch directory outside the project and run each one against a throwaway store.The blueprint covers far more than this block, so I'll run only this block's criteria (fetch, effective-date, health, currencies, stats, history). Each gets a fresh throwaway store copied from a freshly initialized template.Eleven pass and eight fail. The pattern looks like a store mismatch: failures involve counts and visibility across the `db_session` and the app's `get_database`. Before changing any code I'll check the environment and what each side actually sees.The shell exports `DATABASE_URL`, which overrides the `DATABASE_PATH` I set, so my earlier AC runs used the harness-provisioned store. That explains the failures, and it's also a side effect to report: the `fetch-success-stubbed` criterion commits rows, and those landed in that disposable store. I'll re-run the criteria with `DATABASE_URL` explicitly pointing at each throwaway copy.The seven remaining failures share one pattern: they seed rows through `db_session()` and then read them through the app, which opens its own connection. Outside the Drydock harness that rollback transaction isn't shared, so the app can't see the uncommitted seed rows. The shipped `persistence/db.py` exposes an acceptance-transaction hook for exactly this, so I'll check whether the harness joins it and then emulate it for the diagnosis.All seven pass once the criterion's writes share the harness-equivalent transaction, so the failures were the emulation, not the code. I'll confirm the changed-file list and clean up my scratch directory.Everything in this block is implemented and the project's test suite is green. The declared criteria for this block also pass when run with the shared acceptance transaction the harness uses.

**What I built**
- **`fxrates fetch`**: `fetch.download_archive()` is the only network code (urllib, 60 s timeout). The command reads `eurofxref-hist.csv` from the zip in memory and passes it through the same `load_csv_text` pipeline as `load`. Output and exit codes match `load`, and any extra argument is a usage error that doesn't download.
- **`effective_date(db, requested)`**: latest stored date on or before the request, or the latest overall when `None`. Reads through `db.rates.list_all()` on every call.
- **Routes** in `app_server/routes.py`: `/health` (no store dependency), `/currencies`, `/stats`, `/history/{code}`, with `start`/`end` validated by the shared `OptionalIsoDate`. The services live in `fxrates_app/summary.py` with no FastAPI import.

**One real bug I found and fixed:** the generated `list_by_currency` compares every argument it receives, so passing `start_date=None` produced `date >= NULL` and returned nothing. The service now passes only the bounds that are set.

**Test-suite change:** `tests/test_app_factory.py` asserted that no endpoint existed yet, which this block necessarily breaks. I changed it to assert the OpenAPI paths are exactly the four declared endpoints.

**Verification**
- `sh bin/test.sh`: **195 passed**, exit 0 (baseline was 154). New tests: `tests/test_fetch_command.py`, `tests/test_effective_date.py`, `tests/test_http_routes.py`.
- Declared criteria for this block (19 total), run from the blueprint in a scratch directory:
  - 12 pass directly.
  - 7 seed rows through `db_session` and read them through the app. They only pass when the writes share the harness's acceptance transaction (`begin_acceptance_transaction`), which I emulated. With that, all 7 pass.
  - Drydock runs the criteria itself and owns the verdict.
- Not run: `sources/run.sh`, which is the terminal story and outside this block's scope.

**Side effect to know about:** my shell exports `DATABASE_URL` pointing at the harness's disposable store, which overrode my first attempt to redirect runs. The first criteria batch therefore ran against that store, and `fetch-success-stubbed` committed a few 2999-dated rows (ZZF/ZZG) there. I didn't delete them, since that store is harness-owned.

**Choices I made** (also recorded in the decision payload below):
- A bad zip or a missing `eurofxref-hist.csv` exits 1 (operational), not 3. Exit 3 is reserved for a rejected CSV.
- History for a currency with no points returns `count: 0` with null summary fields. The unknown-currency 404 belongs to `FEATURE-HistoryUnknown.md`, which is not in this block.

I did not stage or commit anything.

<blueprint-decisions>
[{"spec":"FEATURE-Fetch.md","severity":"Low","subject":"Failure exit status for undownloadable or invalid archives","decision":"A network error, timeout, non-zip payload, or archive without eurofxref-hist.csv exits 1 with one stderr line and stores nothing. Exit 3 is kept for a rejected CSV only, as the spec states. Is that acceptable, or should a bad archive map to 3?"},{"spec":"FEATURE-History.md","severity":"Low","subject":"Response for a currency with no points in the requested period","decision":"Returns 200 with count 0, null min/max/mean, and an empty points list. The unknown-currency and empty-history behaviour belongs to FEATURE-HistoryUnknown.md and FEATURE-HistoryEmpty.md, so no 404 was added here. Should the owning features change this shape?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- app_server/routes.py
- fxrates_app/commands.py
- fxrates_app/fetch.py
- fxrates_app/effective.py
- fxrates_app/summary.py
- tests/test_app_factory.py
- tests/test_fetch_command.py
- tests/test_effective_date.py
- tests/test_http_routes.py

SUMMARY:
Implemented `fxrates fetch` (download through a replaceable `download_archive`, in-memory zip extraction, loaded through the shared `load_csv_text` pipeline), `effective_date`, and the `/health`, `/currencies`, `/stats`, and `/history/{code}` routes over framework-free services. `sh bin/test.sh` passes 195 tests with exit 0. The 19 declared criteria for this block pass when run with the shared acceptance transaction. Under plain autocommit, 7 of them (those that seed through `db_session` and read through the app) fail, so the harness must join its transaction for them to pass. `sources/run.sh` was not run; it is outside this block's scope.

BLOCKERS:
- None.
