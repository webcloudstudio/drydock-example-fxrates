---
drydock_blueprint_id: 27b45e3e-2a53-4124-8723-4c12c49f4127
drydock_core_id: 27b45e3e-2a53-4124-8723-4c12c49f4127
---
# FEATURE: Stats

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Report counts and first and last publication dates at GET /stats. |
| Depends On | FEATURE-WebServer.md, DATABASE.md |
| Provides | GET /stats |
| Consumes | rates.list_all, app_server.create_app |

## Purpose

`GET /stats` summarizes the store so a caller can see how many dates and rates are held and the range they cover.

## Behavior

- Returns 200 with `{"dates": <n>, "rates": <n>, "first": <date>, "last": <date>}`.
- `rates` is the number of stored rows. `dates` is the number of distinct dates. `first` and `last` are the smallest and largest stored dates.
- With no rows, `dates` and `rates` are 0 and `first` and `last` are `null`.
- All values are computed per request from rows read with `db.rates.list_all()`. Nothing is cached.

## Database Interface

- `FEATURE-RATE-002` — read: list every stored rate - supplies: — - returns: `id`, `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC stats-counts-delta ===
Intent: After seeding two new dates with three rates, GET /stats grows by exactly two dates and three rates, and first and last bound the seeded dates; counts are compared against a read taken before setup.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

seeded = [
    ("2999-09-01", "ZZA", "1.5"),
    ("2999-09-01", "ZZB", "2.5"),
    ("2999-09-02", "ZZA", "1.75"),
]

client = web_client()
with db_session() as db:
    response = client.get("/stats")
    assert response.status_code == 200
    before = response.json()

    for d, c, r in seeded:
        db.rates.replace_rate(date=d, currency=c, rate=r)

    response = client.get("/stats")
    assert response.status_code == 200
    after = response.json()

    seeded_dates = {d for d, _, _ in seeded}
    assert after["dates"] == before["dates"] + len(seeded_dates)
    assert after["rates"] == before["rates"] + len(seeded)
    assert after["first"] <= min(seeded_dates)
    assert after["last"] >= max(seeded_dates)
    assert after["last"] == max(seeded_dates)
=== END AC stats-counts-delta ===

=== AC stats-matches-repository ===
Intent: The stats values equal the figures derived from every row the repository lists, so they come from the store and not from constants.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)

client = web_client()
with db_session() as db:
    db.rates.replace_rate(date="2999-08-01", currency="ZZC", rate="3.25")
    rows = db.rates.list_all()
    dates = sorted({field(r, "date") for r in rows})

    response = client.get("/stats")
    assert response.status_code == 200
    body = response.json()
    assert body["rates"] == len(rows)
    assert body["dates"] == len(dates)
    assert body["first"] == dates[0]
    assert body["last"] == dates[-1]
=== END AC stats-matches-repository ===

=== AC stats-empty-store ===
Intent: On an initialized store holding no rates, stats reports zero counts and null first and last dates.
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
    response = client.get("/stats")
    assert response.status_code == 200
    body = response.json()
    assert body["dates"] == 0
    assert body["rates"] == 0
    assert body["first"] is None
    assert body["last"] is None
=== END AC stats-empty-store ===

## User Acceptance

- None.

## Guardrails

- Stats values come from repository reads on every request and are never cached or hardcoded.
- Stats never writes to the store.
