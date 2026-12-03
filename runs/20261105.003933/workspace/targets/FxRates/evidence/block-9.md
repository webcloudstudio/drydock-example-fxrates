# Evidence: Block 9 · Service (block-9)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 20961
- execution id: 20261105.015859.395Z-c292120e

## Stories built
- A failed download exits 1 and leaves the store unchanged. (fetch-failure) [story]
- Implement fxrates serve on 127.0.0.1 with uvicorn, a default port of 8000, and clean SIGTERM shutdown. (serve-command) [story]
- Refuse history for a currency with no stored rate. (history-unknown) [story]
- Return an empty history when no points match, including when start is after end. (history-empty) [story]
- Return all rates on the effective date at GET /rates/{date}. (rates-by-date) [story]
- Provide rate lookup and cross-rate computation with EUR as the implicit base of 1. (eur-base) [story]

## Acceptance tooling authorization
- FEATURE-EurBase.md#ca5feb86-c583-5928-9386-8c62d71ecddd: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EurBase.md#7375f164-dc16-5fe6-af6b-bc37e0702ae3: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EurBase.md#a5e129bb-b303-566f-9492-003a24d5aa27: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EurBase.md#9a9ae3b1-baac-5525-a99c-80346e19e2b9: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-EurBase.md#dde8b4eb-1e89-52f8-a482-d7cd73f6acee: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-FetchFailure.md#935d55e5-3faa-5a05-93b0-82ad55045de6: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-FetchFailure.md#0806eec9-74f7-52ec-859d-0d96adb34344: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-FetchFailure.md#541526d9-b3ef-528d-ab71-f836f588d409: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-FetchFailure.md#36f18787-8fc9-523b-8636-72183019fb0c: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-HistoryUnknown.md#4a99dbbf-83be-5da0-afc6-2b80008e9327: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-HistoryUnknown.md#4a99dbbf-83be-5da0-afc6-2b80008e9327: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-HistoryUnknown.md#e1aa2c01-d236-53b2-b416-66ff63b4bcf3: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-HistoryUnknown.md#e1aa2c01-d236-53b2-b416-66ff63b4bcf3: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-HistoryUnknown.md#42ae8d14-6b4f-5a61-a321-842cf4138718: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-HistoryUnknown.md#42ae8d14-6b4f-5a61-a321-842cf4138718: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-HistoryEmpty.md#ef40d1c1-8051-5bb4-90e7-503161abb52b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-HistoryEmpty.md#ef40d1c1-8051-5bb4-90e7-503161abb52b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-HistoryEmpty.md#e7b8ce57-c3ca-5318-aa71-db3d681461ab: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-HistoryEmpty.md#e7b8ce57-c3ca-5318-aa71-db3d681461ab: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-HistoryEmpty.md#a5261d4e-9939-54bc-8ca3-046c2621d576: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-HistoryEmpty.md#a5261d4e-9939-54bc-8ca3-046c2621d576: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#36a99037-46ec-5515-8753-2c451737a6f3: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#36a99037-46ec-5515-8753-2c451737a6f3: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#36a99037-46ec-5515-8753-2c451737a6f3: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#0d18ee3c-5a1d-578d-a759-d265328e703a: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#0d18ee3c-5a1d-578d-a759-d265328e703a: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#0d18ee3c-5a1d-578d-a759-d265328e703a: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#5b57bda7-c624-5d3c-b35e-5d2d6ccc7a27: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#5b57bda7-c624-5d3c-b35e-5d2d6ccc7a27: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#5b57bda7-c624-5d3c-b35e-5d2d6ccc7a27: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#d6e81b9d-9a0c-548f-b32b-58eba66c021b: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#d6e81b9d-9a0c-548f-b32b-58eba66c021b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#d6e81b9d-9a0c-548f-b32b-58eba66c021b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#29ac8da4-716f-5647-ae88-e22fe84fcad8: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#29ac8da4-716f-5647-ae88-e22fe84fcad8: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-RatesByDate.md#29ac8da4-716f-5647-ae88-e22fe84fcad8: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-ServeCommand.md#61efc0e3-3f00-5473-a62d-c7159c645397: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-ServeCommand.md#5a155524-6579-5dc0-a932-464d43b638b9: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-ServeCommand.md#802876d9-395f-55e6-862d-50ab48c0d991: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-ServeCommand.md#6c3eab80-44bc-5cf1-b89f-774e795e9567: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 1152)
- implements: FEATURE-FetchFailure.md (SP 1543)
- context: ARCHITECTURE_compact.md (SP 397)
- context: DATABASE_compact.md (SP 334)
- stack: common_compact.md (SP 1653)
- stack: cli.md (SP 2689)
- implements: FEATURE-ServeCommand.md (SP 2086)
- stack: fastapi_compact.md (SP 1122)
- implements: FEATURE-HistoryUnknown.md (SP 1084)
- implements: FEATURE-HistoryEmpty.md (SP 1449)
- implements: FEATURE-RatesByDate.md (SP 2618)
- implements: FEATURE-EurBase.md (SP 2671)

## Build directory changes
- app_server/routes.py
- data/app.db-shm
- data/app.db-wal
- data/logs/test_2026-11-04_210531.log
- fxrates_app/commands.py
- fxrates_app/crossrate.py
- fxrates_app/daily.py
- fxrates_app/serve.py
- fxrates_app/summary.py
- tests/test_app_factory.py
- tests/test_cross_rate.py
- tests/test_fetch_command.py
- tests/test_http_routes.py
- tests/test_serve_command.py

## Pre-build acceptance observation
- RED: ca5feb86-c583-5928-9386-8c62d71ecddd (FEATURE-EurBase.md)
  intent: The ratio is rate(to) divided by rate(from) computed exactly from stored text, and the returned rates and effective date are the ones read from the store; a non-terminating ratio checks the precision to twelve places.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "ca5feb86-c583-5928-9386-8c62d71ecddd.py", line 3, in <module>
        from fxrates_app.crossrate import cross_rate
    ModuleNotFoundError: No module named 'fxrates_app.crossrate'
- RED: 7375f164-dc16-5fe6-af6b-bc37e0702ae3 (FEATURE-EurBase.md)
  intent: EUR is the base with an implicit rate of 1 in either direction, so converting from EUR gives the other rate and converting to EUR gives its reciprocal.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "7375f164-dc16-5fe6-af6b-bc37e0702ae3.py", line 3, in <module>
        from fxrates_app.crossrate import cross_rate
    ModuleNotFoundError: No module named 'fxrates_app.crossrate'
- RED: a5e129bb-b303-566f-9492-003a24d5aa27 (FEATURE-EurBase.md)
  intent: Identical from and to currencies give an exact ratio of 1, both for EUR and for a stored currency.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "a5e129bb-b303-566f-9492-003a24d5aa27.py", line 3, in <module>
        from fxrates_app.crossrate import cross_rate
    ModuleNotFoundError: No module named 'fxrates_app.crossrate'
- RED: 9a9ae3b1-baac-5525-a99c-80346e19e2b9 (FEATURE-EurBase.md)
  intent: A non-EUR currency with no rate on the effective date, and a date before every publication, each raise RateNotFound, which the route maps to 404.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "9a9ae3b1-baac-5525-a99c-80346e19e2b9.py", line 2, in <module>
        from fxrates_app.crossrate import cross_rate, RateNotFound
    ModuleNotFoundError: No module named 'fxrates_app.crossrate'
- RED: dde8b4eb-1e89-52f8-a482-d7cd73f6acee (FEATURE-EurBase.md)
  intent: A date of None uses the latest publication, here a newer fixture date whose rates differ from an older date's so the wrong choice would change the ratio.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "dde8b4eb-1e89-52f8-a482-d7cd73f6acee.py", line 3, in <module>
        from fxrates_app.crossrate import cross_rate
    ModuleNotFoundError: No module named 'fxrates_app.crossrate'
- GREEN (prepassed): 935d55e5-3faa-5a05-93b0-82ad55045de6 (FEATURE-FetchFailure.md)
  intent: When the download raises, fetch exits 1, prints nothing to stdout, and every stored rate is unchanged.
  return code: 0
- GREEN (prepassed): 0806eec9-74f7-52ec-859d-0d96adb34344 (FEATURE-FetchFailure.md)
  intent: Bytes that are not a zip archive make fetch exit 1 with nothing on stdout.
  return code: 0
- GREEN (prepassed): 541526d9-b3ef-528d-ab71-f836f588d409 (FEATURE-FetchFailure.md)
  intent: A valid zip that lacks eurofxref-hist.csv makes fetch exit 1, and nothing is stored from the other member.
  return code: 0
- GREEN (prepassed): 36f18787-8fc9-523b-8636-72183019fb0c (FEATURE-FetchFailure.md)
  intent: An archive whose CSV has an invalid rate is a rejected file: exit 3, nothing on stdout, and the valid first row is not stored.
  return code: 0
- RED: 4a99dbbf-83be-5da0-afc6-2b80008e9327 (FEATURE-HistoryUnknown.md)
  intent: A currency code that nothing has stored gives 404, with and without bounds.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x7d10856abb00>
      code = 'ZZU'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4a99dbbf-83be-5da0-afc6-2b80008e9327.py", line 5, in <module>
        assert client.get(f"/history/{code}").status_code == 404
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e1aa2c01-d236-53b2-b416-66ff63b4bcf3 (FEATURE-HistoryUnknown.md)
  intent: EUR is the base with an implicit rate and no stored rows, so its history is 404.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      client = <starlette.testclient.TestClient object at 0x70e12452b9e0>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e1aa2c01-d236-53b2-b416-66ff63b4bcf3.py", line 4, in <module>
        assert client.get("/history/EUR").status_code == 404
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 42ae8d14-6b4f-5a61-a321-842cf4138718 (FEATURE-HistoryUnknown.md)
  intent: A currency that has stored rates outside the requested range is not unknown: the response is 200, which separates the 404 rule from the empty-period rule.
  return code: 0
- GREEN (prepassed): ef40d1c1-8051-5bb4-90e7-503161abb52b (FEATURE-HistoryEmpty.md)
  intent: A known currency whose stored points all precede the requested start returns the empty summary with status 200.
  return code: 0
- GREEN (prepassed): e7b8ce57-c3ca-5318-aa71-db3d681461ab (FEATURE-HistoryEmpty.md)
  intent: With start later than end, a known currency whose points lie inside both dates still returns the empty summary with status 200.
  return code: 0
- GREEN (prepassed): a5261d4e-9939-54bc-8ca3-046c2621d576 (FEATURE-HistoryEmpty.md)
  intent: An end bound earlier than every stored point of a known currency returns the empty summary with status 200.
  return code: 0
- RED: 36a99037-46ec-5515-8753-2c451737a6f3 (FEATURE-RatesByDate.md)
  intent: A request for a published date returns that date as both effective and requested, with every stored rate as the exact stored text; the fixture rates carry trailing digits that a float conversion would alter.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "36a99037-46ec-5515-8753-2c451737a6f3.py", line 14, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 0d18ee3c-5a1d-578d-a759-d265328e703a (FEATURE-RatesByDate.md)
  intent: A request for a date without a publication answers with the latest earlier publication while echoing the requested date; the earlier of two publications must not be chosen.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0d18ee3c-5a1d-578d-a759-d265328e703a.py", line 19, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 5b57bda7-c624-5d3c-b35e-5d2d6ccc7a27 (FEATURE-RatesByDate.md)
  intent: A date before every stored publication answers 404, which is the status for no publication on or before the date.
  return code: 0
- RED: d6e81b9d-9a0c-548f-b32b-58eba66c021b (FEATURE-RatesByDate.md)
  intent: A malformed date, a month out of range, and a well-formed date that is not a real calendar day each answer 422, never 404 or 200.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      bad = '2025-13-01'
      response = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d6e81b9d-9a0c-548f-b32b-58eba66c021b.py", line 12, in <module>
        assert response.status_code == 422, bad
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: 2025-13-01
- RED: 29ac8da4-716f-5647-ae88-e22fe84fcad8 (FEATURE-RatesByDate.md)
  intent: A rate stored after an earlier request is visible to the next request, since the route holds no cache.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      first = <Response [404 Not Found]>
    --- drydock: end values ---
    Traceback (most recent call last):
      File "29ac8da4-716f-5647-ae88-e22fe84fcad8.py", line 11, in <module>
        assert first.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 61efc0e3-3f00-5473-a62d-c7159c645397 (FEATURE-ServeCommand.md)
  intent: With an initialized scratch store, serve answers GET /health with 200 and status ok within a fixed deadline, and stops with exit 0 after SIGTERM.
  return code: 1
  stderr:
    usage: fxrates [-h] command ...
    fxrates: error: argument command: invalid choice: 'serve' (choose from init, load, fetch)
    
    --- drydock: values at failure ---
      status = None
    --- drydock: end values ---
    Traceback (most recent call last):
      File "61efc0e3-3f00-5473-a62d-c7159c645397.py", line 52, in <module>
        assert status == 200
               ^^^^^^^^^^^^^
    AssertionError
- RED: 5a155524-6579-5dc0-a932-464d43b638b9 (FEATURE-ServeCommand.md)
  intent: Serve against a store file that does not exist exits 1, prints nothing on standard output, and creates no database file or directory.
  return code: 1
  stderr:
    usage: fxrates [-h] command ...
    fxrates: error: argument command: invalid choice: 'serve' (choose from init, load, fetch)
    
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/fxrates', 'serve', '--port', '0'], returncode=2, stdout='', stderr="usage: fxrates [-h] command ...\nfxrates: error: argument command: invalid choice: 'serve' (choose from init, load, fetch)\n")
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5a155524-6579-5dc0-a932-464d43b638b9.py", line 15, in <module>
        assert result.returncode == 1
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 802876d9-395f-55e6-862d-50ab48c0d991 (FEATURE-ServeCommand.md)
  intent: Serve against an existing but empty database file with no rates table exits 1 and leaves the file empty.
  return code: 1
  stderr:
    usage: fxrates [-h] command ...
    fxrates: error: argument command: invalid choice: 'serve' (choose from init, load, fetch)
    
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/fxrates', 'serve', '--port', '0'], returncode=2, stdout='', stderr="usage: fxrates [-h] command ...\nfxrates: error: argument command: invalid choice: 'serve' (choose from init, load, fetch)\n")
    --- drydock: end values ---
    Traceback (most recent call last):
      File "802876d9-395f-55e6-862d-50ab48c0d991.py", line 17, in <module>
        assert result.returncode == 1
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 6c3eab80-44bc-5cf1-b89f-774e795e9567 (FEATURE-ServeCommand.md)
  intent: A --port value that is not an integer is a usage error with exit 2 and nothing on standard output.
  return code: 0

## Post-build programmatic acceptance
- PASS: ca5feb86-c583-5928-9386-8c62d71ecddd (FEATURE-EurBase.md)
  intent: The ratio is rate(to) divided by rate(from) computed exactly from stored text, and the returned rates and effective date are the ones read from the store; a non-terminating ratio checks the precision to twelve places.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7375f164-dc16-5fe6-af6b-bc37e0702ae3 (FEATURE-EurBase.md)
  intent: EUR is the base with an implicit rate of 1 in either direction, so converting from EUR gives the other rate and converting to EUR gives its reciprocal.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a5e129bb-b303-566f-9492-003a24d5aa27 (FEATURE-EurBase.md)
  intent: Identical from and to currencies give an exact ratio of 1, both for EUR and for a stored currency.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9a9ae3b1-baac-5525-a99c-80346e19e2b9 (FEATURE-EurBase.md)
  intent: A non-EUR currency with no rate on the effective date, and a date before every publication, each raise RateNotFound, which the route maps to 404.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: dde8b4eb-1e89-52f8-a482-d7cd73f6acee (FEATURE-EurBase.md)
  intent: A date of None uses the latest publication, here a newer fixture date whose rates differ from an older date's so the wrong choice would change the ratio.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 935d55e5-3faa-5a05-93b0-82ad55045de6 (FEATURE-FetchFailure.md)
  intent: When the download raises, fetch exits 1, prints nothing to stdout, and every stored rate is unchanged.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 0806eec9-74f7-52ec-859d-0d96adb34344 (FEATURE-FetchFailure.md)
  intent: Bytes that are not a zip archive make fetch exit 1 with nothing on stdout.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 541526d9-b3ef-528d-ab71-f836f588d409 (FEATURE-FetchFailure.md)
  intent: A valid zip that lacks eurofxref-hist.csv makes fetch exit 1, and nothing is stored from the other member.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 36f18787-8fc9-523b-8636-72183019fb0c (FEATURE-FetchFailure.md)
  intent: An archive whose CSV has an invalid rate is a rejected file: exit 3, nothing on stdout, and the valid first row is not stored.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 4a99dbbf-83be-5da0-afc6-2b80008e9327 (FEATURE-HistoryUnknown.md)
  intent: A currency code that nothing has stored gives 404, with and without bounds.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e1aa2c01-d236-53b2-b416-66ff63b4bcf3 (FEATURE-HistoryUnknown.md)
  intent: EUR is the base with an implicit rate and no stored rows, so its history is 404.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 42ae8d14-6b4f-5a61-a321-842cf4138718 (FEATURE-HistoryUnknown.md)
  intent: A currency that has stored rates outside the requested range is not unknown: the response is 200, which separates the 404 rule from the empty-period rule.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ef40d1c1-8051-5bb4-90e7-503161abb52b (FEATURE-HistoryEmpty.md)
  intent: A known currency whose stored points all precede the requested start returns the empty summary with status 200.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e7b8ce57-c3ca-5318-aa71-db3d681461ab (FEATURE-HistoryEmpty.md)
  intent: With start later than end, a known currency whose points lie inside both dates still returns the empty summary with status 200.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a5261d4e-9939-54bc-8ca3-046c2621d576 (FEATURE-HistoryEmpty.md)
  intent: An end bound earlier than every stored point of a known currency returns the empty summary with status 200.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 36a99037-46ec-5515-8753-2c451737a6f3 (FEATURE-RatesByDate.md)
  intent: A request for a published date returns that date as both effective and requested, with every stored rate as the exact stored text; the fixture rates carry trailing digits that a float conversion would alter.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 0d18ee3c-5a1d-578d-a759-d265328e703a (FEATURE-RatesByDate.md)
  intent: A request for a date without a publication answers with the latest earlier publication while echoing the requested date; the earlier of two publications must not be chosen.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5b57bda7-c624-5d3c-b35e-5d2d6ccc7a27 (FEATURE-RatesByDate.md)
  intent: A date before every stored publication answers 404, which is the status for no publication on or before the date.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d6e81b9d-9a0c-548f-b32b-58eba66c021b (FEATURE-RatesByDate.md)
  intent: A malformed date, a month out of range, and a well-formed date that is not a real calendar day each answer 422, never 404 or 200.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 29ac8da4-716f-5647-ae88-e22fe84fcad8 (FEATURE-RatesByDate.md)
  intent: A rate stored after an earlier request is visible to the next request, since the route holds no cache.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 61efc0e3-3f00-5473-a62d-c7159c645397 (FEATURE-ServeCommand.md)
  intent: With an initialized scratch store, serve answers GET /health with 200 and status ok within a fixed deadline, and stops with exit 0 after SIGTERM.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5a155524-6579-5dc0-a932-464d43b638b9 (FEATURE-ServeCommand.md)
  intent: Serve against a store file that does not exist exits 1, prints nothing on standard output, and creates no database file or directory.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stderr:
    error: serve failed: store /tmp/drydock-database-config-9rurc9hk/missing/app.db does not exist; run 'fxrates init' first
- PASS: 802876d9-395f-55e6-862d-50ab48c0d991 (FEATURE-ServeCommand.md)
  intent: Serve against an existing but empty database file with no rates table exits 1 and leaves the file empty.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stderr:
    error: serve failed: store /tmp/drydock-database-config-428qdark/empty.db is empty; run 'fxrates init' first
- PASS: 6c3eab80-44bc-5cf1-b89f-774e795e9567 (FEATURE-ServeCommand.md)
  intent: A --port value that is not an integer is a usage error with exit 2 and nothing on standard output.
  target interpreter: /mnt/c/Users/barlo/projects/drydock/uat/FxRates/runs/20261105.003933/build/FxRates/.git/drydock-candidates/d81a50c1-cd10-4932-a8bf-5a17a36dfb4f/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the current state of the files.The block covers six stories. Several are partly present: `fetch` already exits 1 on download and archive failures, and `/history` exists without a 404 or serve command. Serve, `/rates/{date}`, and `crossrate.py` are missing. Next I'll check the persistence API and the existing tests.The existing `/history` test for an unknown currency expects 200, which conflicts with the new history-unknown story. The spec is authoritative, so I'll update that test. Next I need the generated schema API and the rest of the persistence layer, because the serve store check has to go through the shipped library.The shipped persistence layer is off-limits for edits, so I'll reach the store only through `open_database` and the repository. Before writing code I need to check three things: uvicorn's signal handling (it may re-raise SIGTERM and break the exit-0 requirement), existing tests that pin the command list or the unknown-currency behavior, and the installed uvicorn version.Findings that shape the implementation:

- **uvicorn 0.54** re-raises a captured SIGTERM after shutdown, so a plain `uvicorn.run` would end the process by signal, not with exit 0. I'll subclass `Server` so it returns normally.
- **No existing test pins the command list** beyond individual registration checks, so adding `serve` is safe.
- **One existing test** (`test_history_of_an_unknown_currency...`) asserts 200 for an unknown currency, which the history-unknown story reverses. I'll update it to 404.

I'll start with the history 404 rule in the summary service.Most fetch-failure paths already have tests. The one gap is the spec's "download raises **any** exception", since the current handler only catches `OSError`. I'll widen that handler and the archive-read step.That python patch added a pointless `_unused_dsn` import, which I'll remove. The file-changed note means I should re-read before editing again.I'll clean up the imports and add the `serve` handler and its registration.Now the serve module: the pre-bind store check, plus a uvicorn server subclass that returns normally on SIGTERM.I left a meaningless `getsignal` guard in `capture_signals`. I'll remove it, since the override should always install the handlers.Next: the cross-rate module, the per-date rates service, and the routes.Now I'll update the contradicted test and add route tests for the new behavior.Next, the cross-rate tests and serve tests, following the existing `tmp_path` store fixture pattern.I left an unused `_no_capture` fixture in the serve tests. I'll remove it and its `Iterator` import, then run the whole suite.One failure, and it is expected: `test_app_factory.py` pins the endpoint set as of the previous block. `/rates/{date}` is now a declared endpoint, so I'll add it to that set.The suite is green at 233. Next I'll verify the serve behavior end to end against the real `./fxrates` executable, using a scratch store outside the project. That covers the port poll, SIGTERM, exit status, and empty stdout.The command hung, and the listing shows no `app.db` even though init returned 0. That suggests `serve --port 0` may have started listening rather than refusing. I'll stop the background job and check the state directly.My `pkill -f` pattern matched the shell running that command, which killed it (exit 144). I'll check for the stray process by PID instead.The serve process (PID 2060082) is running, so the store check passed and the file didn't land where I expected. Probably `DATABASE_URL` is set in this shell's environment and overrides `DATABASE_PATH`. I'll stop that PID and check the environment.The shell's inherited `DATABASE_URL` points at the harness-provisioned store, which overrode my `DATABASE_PATH`. My init ran against that store. Init is idempotent (`CREATE ... IF NOT EXISTS`, no data change), but I'll leave that store alone from here and unset `DATABASE_URL` for my own checks, pointing `DATABASE_PATH` at a scratch file.Missing-store refusal works (exit 1, empty stdout, no file created), and init creates the scratch store. Now the full serve-and-SIGTERM probe.The serve path checks out: `/health` returns 200 with `{"status": "ok"}`, SIGTERM gives exit 0, and stdout and stderr are both empty. Next I'll add a test for the widened fetch failure path (a non-`OSError` exception from the download), then run the project's own test command, `sh bin/test.sh`.All 235 tests pass under `sh bin/test.sh` (exit 0). I'll clean up my scratch directory and get the list of changed files for the report.RESULT: SUCCESS

The six stories in this block are implemented. `sh bin/test.sh` runs 235 tests, all passing, exit 0. I did not run the programmatic acceptance criteria directly; Drydock runs those. I checked `serve` end to end against the real `./fxrates` executable.

FILES CHANGED:
- app_server/routes.py
- fxrates_app/commands.py
- fxrates_app/summary.py
- fxrates_app/serve.py (new)
- fxrates_app/crossrate.py (new)
- fxrates_app/daily.py (new)
- tests/test_app_factory.py
- tests/test_fetch_command.py
- tests/test_http_routes.py
- tests/test_cross_rate.py (new)
- tests/test_serve_command.py (new)

SUMMARY:
- **fetch-failure:** `fetch` now exits 1 for any exception from the download, and for any unusable archive. It writes one stderr line and nothing to stdout. A rejected CSV still exits 3. Nothing is stored in any failure case.
- **serve-command:** `fxrates serve [--port n]` binds 127.0.0.1, defaults to 8000, and prints nothing to stdout. A non-integer or out-of-range port exits 2. Before binding, it checks that the store exists and declares `rates`. A missing or zero-byte store exits 1 without being opened or created. SIGTERM exits 0.
- **history-unknown / history-empty:** a currency with no stored rate at all now returns 404, including with bounds and for EUR. A known currency with no points in the period, including `start` after `end`, returns 200 with count 0.
- **rates-by-date:** `GET /rates/{date}` returns the effective publication's rates as stored text. A date with no earlier publication returns 404. A malformed or impossible date returns 422.
- **eur-base:** `cross_rate` returns the exact Decimal ratio (unrounded) with EUR as the implicit 1. A missing currency or no publication raises `RateNotFound`.

Choices you may want to redirect:
- The existing test that expected 200 for an unknown currency now expects 404, per the history-unknown spec. I also added `/rates/{date}` to the endpoint-set test.
- The serve store check refuses a zero-byte file before opening it, because opening SQLite can write to the file. The check does not use `sqlite3` directly; it goes through the shipped persistence library.
- uvicorn 0.54 re-raises SIGTERM after shutdown, which would end the process by signal rather than exit 0. I subclassed `uvicorn.Server` to return normally instead. This depends on uvicorn's `capture_signals` method name, which is pinned by `uv.lock`.
- uvicorn's logging is disabled (`log_config=None`) so it does not write to stdout.

Operational note: this shell has `DATABASE_URL` set to the harness store (`.drydock-tests/store-6r2ogmbo/app.db`), which overrides `DATABASE_PATH`. My first `fxrates init` ran against that store. Init is idempotent (`CREATE ... IF NOT EXISTS`), so no rows changed, but the harness store was touched. All later checks used `env -u DATABASE_URL` with a scratch path.

Restart notice: server code changed; a restart is required to pick up the new routes and `serve` command (`Restart required — run the start script or equivalent.`).

RESULT: SUCCESS. No commits were made.

<blueprint-decisions>
[{"spec":"FEATURE-ServeCommand.md","severity":"Low","subject":"Store check and SIGTERM exit","decision":"A zero-byte file is refused before it is opened, because opening SQLite may write to it. SIGTERM is handled by a uvicorn.Server subclass that returns normally, since uvicorn 0.54 would otherwise re-raise the signal and end with a non-zero status. Is that acceptable, or should this change on replan?"}]
</blueprint-decisions>The background command `bbejnhp2d` was stopped at its time limit. It was the first end-to-end serve check, which hung. I'm not restarting it. I killed the server it had left running earlier (PID 2060082), and a process check now shows no `serve` or probe processes left behind.

The serve behavior was verified in a separate run that completed: `/health` returned 200 with `{"status": "ok"}`, SIGTERM gave exit 0, and stdout and stderr were empty. The earlier result stands, and the build is unchanged since my last report.
