---
drydock_blueprint_id: b6d18a42-b40e-40de-9768-8786db583770
drydock_core_id: b6d18a42-b40e-40de-9768-8786db583770
---
# FEATURE: Rates By Date

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Return every rate on the effective publication date for a requested date at GET /rates/{date}. |
| Depends On | FEATURE-EffectiveDate.md, FEATURE-WebServer.md, DATABASE.md |
| Provides | GET /rates/{date} |
| Consumes | rates.effective_date, rates.list_by_date, app_server.validation |

## Purpose

Serve the euro reference rates published on a date. A request for a date the ECB did not publish on, such as a weekend, answers with the latest earlier publication.

## Routes

| Route | Success | Errors |
|-------|---------|--------|
| `GET /rates/{date}` | 200 JSON body | 404 when no publication exists on or before the date; 422 when the path date is malformed or not a real calendar date |

Success body:

```text
{"date": <effective date>, "requested": <requested date>, "base": "EUR", "rates": {<code>: <stored rate text>, ...}}
```

## Behavior

- The path date is validated by the shared `app_server.validation` ISO date type. `2025-13-01` and `2025-02-30` both give 422.
- The effective date comes from `rates.effective_date(db, requested)`. `None` gives 404.
- `rates` holds every currency with a rate on the effective date, read through `db.rates.list_by_date(date=effective)`. Each value is the stored text as a JSON string and is never converted through a float.
- `requested` echoes the path date.
- The router is registered so that a literal `/rates/latest` route can be added ahead of this parameterized route.
- Each request opens the store afresh. Nothing is cached.

## Database Interface

- `FEATURE-RATE-003` — read: list the rates published on a date - supplies: `date` - returns: `id`, `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC rates-by-date-exact ===
Intent: A request for a published date returns that date as both effective and requested, with every stored rate as the exact stored text; the fixture rates carry trailing digits that a float conversion would alter.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

published = "2997-03-14"
stored = {"ZZA": "0.943", "ZZB": "161.5", "ZZC": "1.0393"}
route = "/rates/{date}"

with db_session() as db:
    for code, text in stored.items():
        db.rates.replace_rate(date=published, currency=code, rate=text)

    client = web_client()
    response = client.get(route.format(date=published))
    assert response.status_code == 200
    body = response.json()
    assert body == {
        "date": published,
        "requested": published,
        "base": "EUR",
        "rates": stored,
    }
=== END AC rates-by-date-exact ===

=== AC rates-by-date-fallback ===
Intent: A request for a date without a publication answers with the latest earlier publication while echoing the requested date; the earlier of two publications must not be chosen.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

older = "2997-03-10"
newer = "2997-03-14"
requested = "2997-03-16"
older_rates = {"ZZA": "1.1"}
newer_rates = {"ZZA": "1.2", "ZZB": "2.2"}
route = "/rates/{date}"

with db_session() as db:
    for code, text in older_rates.items():
        db.rates.replace_rate(date=older, currency=code, rate=text)
    for code, text in newer_rates.items():
        db.rates.replace_rate(date=newer, currency=code, rate=text)

    client = web_client()
    response = client.get(route.format(date=requested))
    assert response.status_code == 200
    body = response.json()
    assert body["date"] == newer
    assert body["requested"] == requested
    assert body["base"] == "EUR"
    assert body["rates"] == newer_rates
=== END AC rates-by-date-fallback ===

=== AC rates-by-date-no-publication ===
Intent: A date before every stored publication answers 404, which is the status for no publication on or before the date.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

route = "/rates/{date}"

with db_session() as db:
    db.rates.replace_rate(date="2997-03-14", currency="ZZA", rate="1.1")
    client = web_client()
    response = client.get(route.format(date="1900-01-01"))
    assert response.status_code == 404
=== END AC rates-by-date-no-publication ===

=== AC rates-by-date-invalid-date ===
Intent: A malformed date, a month out of range, and a well-formed date that is not a real calendar day each answer 422, never 404 or 200.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

route = "/rates/{date}"
bad_dates = ["2025-13-01", "2025-02-30", "not-a-date", "2025-1-5"]

with db_session() as db:
    db.rates.replace_rate(date="2997-03-14", currency="ZZA", rate="1.1")
    client = web_client()
    for bad in bad_dates:
        response = client.get(route.format(date=bad))
        assert response.status_code == 422, bad
=== END AC rates-by-date-invalid-date ===

=== AC rates-by-date-sees-new-rows ===
Intent: A rate stored after an earlier request is visible to the next request, since the route holds no cache.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

published = "2997-04-02"
route = "/rates/{date}"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZA", rate="1.5")
    client = web_client()
    first = client.get(route.format(date=published))
    assert first.status_code == 200
    assert first.json()["rates"] == {"ZZA": "1.5"}

    db.rates.replace_rate(date=published, currency="ZZB", rate="2.5")
    second = client.get(route.format(date=published))
    assert second.status_code == 200
    assert second.json()["rates"] == {"ZZA": "1.5", "ZZB": "2.5"}
=== END AC rates-by-date-sees-new-rows ===

## User Acceptance

- None.

## Guardrails

- Rates are returned as the stored text and never converted through a float.
- Reach the store only through the repository; write no SQL.
- Do not hardcode a rate, a date, or a count.
- Do not add the `/rates/latest` route here; the router must leave room for it ahead of `/rates/{date}`.
