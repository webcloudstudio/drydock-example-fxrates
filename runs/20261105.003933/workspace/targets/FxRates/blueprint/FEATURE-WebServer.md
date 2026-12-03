---
drydock_blueprint_id: 9016fbe6-a38b-4cd1-b5e4-f061c1bb5f2b
drydock_core_id: 9016fbe6-a38b-4cd1-b5e4-f061c1bb5f2b
---
# FEATURE: Web Server

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | FastAPI application factory, per-request store access, and shared request validators. |
| Depends On | DATABASE.md |
| Provides | app_server.create_app, app_server.validation |
| Consumes | persistence.open_database, fxrates_app.config.database_dsn |

## Purpose

Stand up the FastAPI application that later stories add endpoints to, and the shared validators that
produce status 422 for malformed requests. This story adds no endpoint.

## Interface

- `app_server/main.py`: `create_app() -> FastAPI` and a module-level `app = create_app()`, served as
  `uvicorn app_server.main:app`. Each call to `create_app()` returns a new application.
- `app_server/testing.py`: `web_client() -> TestClient`, which returns
  `fastapi.testclient.TestClient(create_app())`.
- Store access: each request opens the store through `open_database(database_dsn())` and closes it
  afterwards. Nothing read from the store is cached between requests.
- `app_server/validation.py` exports three annotated types for route parameters. Each works as a path
  or query parameter, because it carries only a validator and no `Path` or `Query` marker. A failed
  validator produces status 422 through FastAPI request validation.
  - `IsoDate`: a string matching `YYYY-MM-DD` that is a real calendar date. `2025-02-30` and
    `2025-13-01` are refused.
  - `Amount`: a string matching `[0-9]+(\.[0-9]+)?`, kept as given.
  - `OptionalIsoDate`: like `IsoDate`, or `None`. Use it as `start: OptionalIsoDate = None`.

## Database Interface

- None — persistence is owned by DATABASE.md.

## Programmatic Acceptance

=== AC app-factory ===
Intent: create_app returns a fresh FastAPI application on each call, the module-level app is a FastAPI instance, and web_client returns a TestClient. No endpoint is invoked, because endpoints belong to later stories.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.main import app, create_app
from app_server.testing import web_client

first = create_app()
second = create_app()
assert isinstance(first, FastAPI)
assert isinstance(second, FastAPI)
assert first is not second
assert isinstance(app, FastAPI)

client = web_client()
assert isinstance(client, TestClient)
=== END AC app-factory ===

=== AC validation-date ===
Intent: IsoDate accepts real calendar dates, including a leap day, and refuses impossible or malformed dates with 422, as a path parameter. Fixtures are bound once and used on both sides.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.validation import IsoDate

probe = FastAPI()

@probe.get("/d/{d}")
def d_route(d: IsoDate):
    return {"d": d}

assert d_route("2025-01-17") == {"d": "2025-01-17"}

client = TestClient(probe)

for good in ["2025-01-17", "2024-02-29"]:
    response = client.get(f"/d/{good}")
    assert response.status_code == 200
    assert response.json()["d"] == good

for bad in ["2025-02-30", "2025-13-01", "2025-02-29", "2025-1-02", "20250102", "abc"]:
    response = client.get(f"/d/{bad}")
    assert response.status_code == 422, bad
=== END AC validation-date ===

=== AC validation-amount ===
Intent: Amount accepts digits with an optional fractional part and echoes the string as given; it refuses malformed values and a missing required parameter with 422.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.validation import Amount

probe = FastAPI()

@probe.get("/a")
def a_route(amount: Amount):
    return {"amount": amount}

assert a_route("100") == {"amount": "100"}

client = TestClient(probe)

for good in ["100", "250.25", "0", "0.50"]:
    response = client.get("/a", params={"amount": good})
    assert response.status_code == 200
    assert response.json()["amount"] == good

for bad in ["abc", "1.", ".5", "-1", "1e3", "1,5", ""]:
    response = client.get("/a", params={"amount": bad})
    assert response.status_code == 422, bad

assert client.get("/a").status_code == 422
=== END AC validation-amount ===

=== AC validation-optional-date ===
Intent: OptionalIsoDate may be omitted, passes a valid date through unchanged, and refuses a malformed value with 422 as a query parameter.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.validation import OptionalIsoDate

probe = FastAPI()

@probe.get("/o")
def o_route(start: OptionalIsoDate = None, end: OptionalIsoDate = None):
    return {"start": start, "end": end}

assert o_route() == {"start": None, "end": None}

client = TestClient(probe)

response = client.get("/o")
assert response.status_code == 200
assert response.json() == {"start": None, "end": None}

start = "2025-01-20"
end = "2025-01-24"
response = client.get("/o", params={"start": start, "end": end})
assert response.status_code == 200
assert response.json() == {"start": start, "end": end}

for bad in ["2025-01-31-x", "2025-02-30", "nope"]:
    assert client.get("/o", params={"start": bad}).status_code == 422, bad
    assert client.get("/o", params={"end": bad}).status_code == 422, bad
=== END AC validation-optional-date ===

## User Acceptance

- None.

## Guardrails

- Do not add any endpoint in this story.
- Do not cache data read from the store between requests.
- Do not open a database driver directly; use `open_database`.
