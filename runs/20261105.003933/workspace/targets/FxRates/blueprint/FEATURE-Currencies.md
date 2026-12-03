---
drydock_blueprint_id: 827bcfda-9072-4f97-8a9b-e28e2ba3b17c
drydock_core_id: 827bcfda-9072-4f97-8a9b-e28e2ba3b17c
---
# FEATURE: Currencies

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | List every currency with at least one stored rate at GET /currencies. |
| Depends On | FEATURE-WebServer.md, DATABASE.md |
| Provides | GET /currencies |
| Consumes | rates.list_all, app_server.create_app |

## Purpose

`GET /currencies` tells a caller which currencies the store can answer for.

## Behavior

- Returns 200 with `{"base": "EUR", "currencies": [<code>, ...]}`.
- The list holds each currency with at least one stored rate, once, in ascending order.
- EUR appears only if it has a stored rate. A currency with only `N/A` values is never stored, so it is absent.
- The list is computed per request from `db.rates.list_all()`.

## Database Interface

- `FEATURE-RATE-002` — read: list every stored rate - supplies: — - returns: `currency`

## Programmatic Acceptance

=== AC currencies-lists-seeded ===
Intent: Seeded currencies appear in the response exactly once and the whole list is ascending and duplicate free, with base EUR.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

seeded = [
    ("2999-07-01", "ZZB", "2.5"),
    ("2999-07-01", "ZZA", "1.5"),
    ("2999-07-02", "ZZA", "1.6"),
]

client = web_client()
with db_session() as db:
    for d, c, r in seeded:
        db.rates.replace_rate(date=d, currency=c, rate=r)

    response = client.get("/currencies")
    assert response.status_code == 200
    body = response.json()
    assert body["base"] == "EUR"
    codes = body["currencies"]
    assert codes == sorted(set(codes))
    for _, c, _ in seeded:
        assert codes.count(c) == 1
=== END AC currencies-lists-seeded ===

=== AC currencies-matches-repository ===
Intent: The listed currencies equal the sorted distinct currencies derived from every stored row, so the list comes from the store.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)

client = web_client()
with db_session() as db:
    db.rates.replace_rate(date="2999-06-01", currency="ZZD", rate="4.5")
    expected = sorted({field(r, "currency") for r in db.rates.list_all()})

    response = client.get("/currencies")
    assert response.status_code == 200
    assert response.json()["currencies"] == expected
=== END AC currencies-matches-repository ===

=== AC currencies-empty-store ===
Intent: On an initialized store with no rates the currency list is empty and the base is still EUR.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from drydock_acceptance import database_environment
from persistence import initialize_database
from fxrates_app.config import database_dsn
from app_server.testing import web_client

with database_environment(url="empty.db") as root:
    db = initialize_database(database_dsn())
    db.close()
    client = web_client()
    response = client.get("/currencies")
    assert response.status_code == 200
    body = response.json()
    assert body["base"] == "EUR"
    assert body["currencies"] == []
=== END AC currencies-empty-store ===

## User Acceptance

- None.

## Guardrails

- EUR is never added to the list unless it has a stored rate.
- The currency list is derived from stored rows on every request and is never hardcoded.
