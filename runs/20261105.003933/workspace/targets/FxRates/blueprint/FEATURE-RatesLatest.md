---
drydock_blueprint_id: 6576c657-f4de-4ed1-af19-73ecb9a398e3
drydock_core_id: 6576c657-f4de-4ed1-af19-73ecb9a398e3
---
# FEATURE: Rates Latest

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Return the rates of the latest publication at GET /rates/latest. |
| Depends On | FEATURE-RatesByDate.md, FEATURE-EffectiveDate.md, DATABASE.md |
| Provides | GET /rates/latest |
| Consumes | rates.effective_date, rates.list_by_date, GET /rates/{date} |

## Purpose

Serve the most recent ECB publication without the caller knowing its date.

## Routes

| Route | Success | Errors |
|-------|---------|--------|
| `GET /rates/latest` | 200 JSON body | 404 when the store holds no rates |

Success body is the same shape as `GET /rates/{date}` with `"requested": "latest"`:

```text
{"date": <latest publication date>, "requested": "latest", "base": "EUR", "rates": {<code>: <stored rate text>, ...}}
```

## Behavior

- The latest date comes from `rates.effective_date(db, None)`. `None` gives 404.
- The route is registered before `/rates/{date}` so that `latest` is never validated as a date and never yields 422.
- Rates are read through `db.rates.list_by_date(date=latest)` and returned as stored text.
- Nothing is cached between requests.

## Database Interface

- `FEATURE-RATE-003` — read: list the rates published on a date - supplies: `date` - returns: `id`, `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC rates-latest-newest ===
Intent: The route returns the newest publication with requested set to latest; the expected date is derived from the rows list_all returns, and the fixture adds a newer date than any real publication.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)

older = "2996-05-01"
newer = "2996-05-02"
older_rates = {"ZZA": "1.1"}
newer_rates = {"ZZA": "1.2", "ZZB": "9.75"}
route = "/rates/latest"

with db_session() as db:
    for code, text in older_rates.items():
        db.rates.replace_rate(date=older, currency=code, rate=text)
    for code, text in newer_rates.items():
        db.rates.replace_rate(date=newer, currency=code, rate=text)

    latest = max(field(r, "date") for r in db.rates.list_all())
    assert latest == newer

    client = web_client()
    response = client.get(route)
    assert response.status_code == 200
    assert response.json() == {
        "date": latest,
        "requested": "latest",
        "base": "EUR",
        "rates": newer_rates,
    }
=== END AC rates-latest-newest ===

=== AC rates-latest-not-a-date ===
Intent: The literal latest route is matched ahead of the parameterized date route, so the response is 200 and never the 422 a date validator would give for the word latest.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

route = "/rates/latest"

with db_session() as db:
    db.rates.replace_rate(date="2996-06-01", currency="ZZA", rate="1.1")
    client = web_client()
    response = client.get(route)
    assert response.status_code != 422
    assert response.status_code == 200
=== END AC rates-latest-not-a-date ===

=== AC rates-latest-sees-new-publication ===
Intent: A publication stored after an earlier request becomes the latest for the next request, since nothing is cached.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

first_date = "2996-07-01"
second_date = "2996-07-02"
route = "/rates/latest"

with db_session() as db:
    db.rates.replace_rate(date=first_date, currency="ZZA", rate="1.1")
    client = web_client()
    one = client.get(route)
    assert one.status_code == 200
    assert one.json()["date"] == first_date

    db.rates.replace_rate(date=second_date, currency="ZZA", rate="1.2")
    two = client.get(route)
    assert two.status_code == 200
    assert two.json()["date"] == second_date
=== END AC rates-latest-sees-new-publication ===

=== AC rates-latest-empty-store ===
Intent: An initialized store holding no rates answers 404 at the latest route; the scratch store is created through the product init command and nothing is loaded.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from drydock_acceptance import database_environment
from cli.testing import cli_runner
from app_server.testing import web_client

route = "/rates/latest"

with database_environment(url="empty-latest.db") as root:
    code, out, err = cli_runner("init")
    assert code == 0
    client = web_client()
    response = client.get(route)
    assert response.status_code == 404
=== END AC rates-latest-empty-store ===

## User Acceptance

- None.

## Guardrails

- Register `/rates/latest` before `/rates/{date}`.
- Rates are returned as stored text and never converted through a float.
- Do not hardcode a date or a rate; every value comes from a query.
