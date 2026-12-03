# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 16532
- execution id: 20261105.040617.084Z-5557532d

## Stories built
- Validate complete ECB CSV files and atomically replace stored rates. (ecb-loader) [story]
- List currencies represented by stored rates. (api-currencies) [story]
- Serve health and database statistics routes. (api-foundation) [story]
- Return rates for an effective publication date or the latest publication. (api-rates) [story]
- Convert amounts between currencies with exact decimal arithmetic. (api-convert) [story]
- Return bounded currency history and exact summary statistics. (api-history) [story]
- Initialize the selected database through the persistence initializer. (init-command) [story]

## Acceptance tooling authorization
- FEATURE-Database-Init.md#f13daa9f-dadd-5d65-be5e-32e5c8754962: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-Database-Init.md#58676b3e-e09a-5fe4-af41-602ed9af94e8: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Loader.md#cecbb107-6c16-57a8-9f97-3976b76613db: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Loader.md#80a4b527-6812-5f12-9f70-b50af51341bc: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#e975eb61-e1f3-5ddc-aa5f-1a890cb53def: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#87547704-92f3-5e55-8ba5-0ea4d55a0aaf: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Health-Stats.md#db292c30-ed7d-5268-a9db-5d45468445f6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#bf1d093a-f3dc-5818-a715-63848d5cd800: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Convert.md#5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#c335e5bd-af83-5099-aaa9-e7a8a3fb51a6: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#c335e5bd-af83-5099-aaa9-e7a8a3fb51a6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#c335e5bd-af83-5099-aaa9-e7a8a3fb51a6: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#d697fdd1-ea3c-5778-b915-8e2af0c78837: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#d697fdd1-ea3c-5778-b915-8e2af0c78837: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#d697fdd1-ea3c-5778-b915-8e2af0c78837: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#dedf6d7b-3761-563b-bfd8-82082e699dde: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#dedf6d7b-3761-563b-bfd8-82082e699dde: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Rates.md#dedf6d7b-3761-563b-bfd8-82082e699dde: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=httpx2; scope=test; authorization=existing Target environment

## Reusable compacts
- DATABASE_compact.md

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 752)
- implements: FEATURE-ECB-Loader.md (SP 1072)
- context: eurofxref-hist_2025-01.csv (SP 411)
- context: eurofxref-hist_2025-02-03_04.csv (SP 44)
- context: eurofxref-hist_bad.csv (SP 16)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE.md (SP 1596)
- stack: common_compact.md (SP 1079)
- stack: sqlite_compact.md (SP 2451)
- implements: FEATURE-API-Currencies.md (SP 610)
- stack: fastapi_compact.md (SP 732)
- implements: FEATURE-API-Health-Stats.md (SP 826)
- implements: FEATURE-API-Rates.md (SP 916)
- implements: FEATURE-API-Convert.md (SP 992)
- implements: FEATURE-API-History.md (SP 1123)
- implements: FEATURE-Database-Init.md (SP 733)
- stack: cli.md (SP 1755)

## Build directory changes
- app_server/main.py
- cli/__init__.py
- cli/commands.py
- cli/parser.py
- data/app.db-shm
- data/app.db-wal
- services/__init__.py
- services/ecb_loader.py
- tests/test_cli_foundation.py
- tests/test_service_block.py

## Pre-build acceptance observation
- RED: f13daa9f-dadd-5d65-be5e-32e5c8754962 (FEATURE-Database-Init.md)
  intent: The explicit init command creates a newly selected database store and succeeds again when repeated.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 1
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f13daa9f-dadd-5d65-be5e-32e5c8754962.py", line 7, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: 58676b3e-e09a-5fe4-af41-602ed9af94e8 (FEATURE-Database-Init.md)
  intent: Reinitialization preserves an existing rate in the selected database.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 1
    --- drydock: end values ---
    Traceback (most recent call last):
      File "58676b3e-e09a-5fe4-af41-602ed9af94e8.py", line 7, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: cecbb107-6c16-57a8-9f97-3976b76613db (FEATURE-ECB-Loader.md)
  intent: The loader stores supplied published rate text without normalization and replaces a matching stored rate.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "cecbb107-6c16-57a8-9f97-3976b76613db.py", line 5, in <module>
        from services.ecb_loader import load_ecb_file
    ModuleNotFoundError: No module named 'services'
- RED: 80a4b527-6812-5f12-9f70-b50af51341bc (FEATURE-ECB-Loader.md)
  intent: A malformed rate in any row rejects the complete file before its valid earlier row can be stored.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "80a4b527-6812-5f12-9f70-b50af51341bc.py", line 5, in <module>
        from services.ecb_loader import load_ecb_file
    ModuleNotFoundError: No module named 'services'
- RED: 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3e9da123-2d89-5b81-bc17-7a593843df30.py", line 15, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a70daa55-007a-538d-b4b1-3477bf87d066.py", line 5, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e975eb61-e1f3-5ddc-aa5f-1a890cb53def.py", line 5, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "87547704-92f3-5e55-8ba5-0ea4d55a0aaf.py", line 9, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "db292c30-ed7d-5268-a9db-5d45468445f6.py", line 15, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "bf1d093a-f3dc-5818-a715-63848d5cd800.py", line 26, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      missing = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d.py", line 12, in <module>
        assert missing.status_code == 422
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c335e5bd-af83-5099-aaa9-e7a8a3fb51a6.py", line 13, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d697fdd1-ea3c-5778-b915-8e2af0c78837.py", line 12, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      malformed = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "dedf6d7b-3761-563b-bfd8-82082e699dde.py", line 14, in <module>
        assert malformed.status_code == 422
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: f8f78590-20e1-5eff-9af5-be7950bc494b (FEATURE-API-History.md)
  intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f8f78590-20e1-5eff-9af5-be7950bc494b.py", line 16, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 34b66b3a-4b9a-5288-8e7d-50bb446b3b9c (FEATURE-API-History.md)
  intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "34b66b3a-4b9a-5288-8e7d-50bb446b3b9c.py", line 8, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 35f32569-dd92-5888-b737-0c4fecf5e524 (FEATURE-API-History.md)
  intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x7304d54a9400>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "35f32569-dd92-5888-b737-0c4fecf5e524.py", line 8, in <module>
        assert client.get("/history/ZZZ", params={"start": "2099-13-01"}).status_code == 422
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: f13daa9f-dadd-5d65-be5e-32e5c8754962 (FEATURE-Database-Init.md)
  intent: The explicit init command creates a newly selected database store and succeeds again when repeated.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 58676b3e-e09a-5fe4-af41-602ed9af94e8 (FEATURE-Database-Init.md)
  intent: Reinitialization preserves an existing rate in the selected database.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: cecbb107-6c16-57a8-9f97-3976b76613db (FEATURE-ECB-Loader.md)
  intent: The loader stores supplied published rate text without normalization and replaces a matching stored rate.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 80a4b527-6812-5f12-9f70-b50af51341bc (FEATURE-ECB-Loader.md)
  intent: A malformed rate in any row rejects the complete file before its valid earlier row can be stored.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e975eb61-e1f3-5ddc-aa5f-1a890cb53def (FEATURE-API-Health-Stats.md)
  intent: The health route is reachable and returns the service health response.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 87547704-92f3-5e55-8ba5-0ea4d55a0aaf (FEATURE-API-Health-Stats.md)
  intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db292c30-ed7d-5268-a9db-5d45468445f6 (FEATURE-API-Health-Stats.md)
  intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bf1d093a-f3dc-5818-a715-63848d5cd800 (FEATURE-API-Convert.md)
  intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f74fc1c-8e2d-518e-8fb6-3d56f69ab11d (FEATURE-API-Convert.md)
  intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c335e5bd-af83-5099-aaa9-e7a8a3fb51a6 (FEATURE-API-Rates.md)
  intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d697fdd1-ea3c-5778-b915-8e2af0c78837 (FEATURE-API-Rates.md)
  intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: dedf6d7b-3761-563b-bfd8-82082e699dde (FEATURE-API-Rates.md)
  intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f8f78590-20e1-5eff-9af5-be7950bc494b (FEATURE-API-History.md)
  intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 34b66b3a-4b9a-5288-8e7d-50bb446b3b9c (FEATURE-API-History.md)
  intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 35f32569-dd92-5888-b737-0c4fecf5e524 (FEATURE-API-History.md)
  intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
<reusable-compact filename="DATABASE.md">
- Rates are stored as text and preserve the ECB’s exact spelling. The unique key is `(date, currency)`.
- Application access uses `persistence.open_database(dsn)` and generated `db.rates.get(date=..., currency=...)`, `db.rates.list(...)`, and `db.rates.upsert(date=..., currency=..., rate=...)` operations. Do not access the database driver directly or author SQL.
- Resolve the database from `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`.
- Explicit initialization uses `persistence.initialize_database(dsn)`, preserves existing data, and requires closing the returned database handle. Ordinary opens do not initialize the schema.
</reusable-compact>

RESULT: SUCCESS

FILES CHANGED:
- `services/__init__.py`
- `services/ecb_loader.py`
- `app_server/main.py`
- `cli/parser.py`
- `cli/commands.py`
- `cli/__init__.py`
- `tests/test_service_block.py`
- `tests/test_cli_foundation.py`

SUMMARY:
Implemented complete-file ECB CSV validation and loading, rates, currencies, health, stats, conversion, and history routes, plus `init`, `load`, and `serve` command handling. Updated the existing CLI test for the usage exit code.

Checks run: `pytest -q` passed (18 tests); `sh sources/run.sh` passed (35/35). Restart required — run the start script or equivalent. No known blockers.
