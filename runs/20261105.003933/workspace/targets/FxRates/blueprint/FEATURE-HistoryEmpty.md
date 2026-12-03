---
drydock_blueprint_id: 935df9d7-1d23-4584-871d-3b2142518bd2
drydock_core_id: 935df9d7-1d23-4584-871d-3b2142518bd2
---
# FEATURE: History Empty

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Return an empty history summary when no stored point of a known currency matches the period. |
| Depends On | FEATURE-History.md |
| Consumes | GET /history/{code} |

## Purpose

When a currency has stored rates but none fall within the requested period, `GET /history/{code}` responds 200 with `count` 0, `min`, `max` and `mean` null, and `points` an empty list. This includes a `start` that is after `end`.

## Behavior

- Empty period: 200, `count` 0, `min`/`max`/`mean` null, `points` `[]`.
- `start` after `end`: the same empty body with status 200, not 422.
- A currency with no stored rate at all is not this case; it gives 404 under `FEATURE-HistoryUnknown.md`.

## Database Interface

- None — persistence is owned by FEATURE-History.md.

## Programmatic Acceptance

=== AC history-empty-after-range ===
Intent: A known currency whose stored points all precede the requested start returns the empty summary with status 200.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

currency = "ZZK"
stored_date = "2999-06-01"
start = "2999-12-01"

with db_session() as db:
    db.rates.replace_rate(date=stored_date, currency=currency, rate="4.5")

    client = web_client()
    response = client.get(f"/history/{currency}", params={"start": start})
    assert response.status_code == 200
    body = response.json()
    assert body["currency"] == currency
    assert body["count"] == 0
    assert body["min"] is None
    assert body["max"] is None
    assert body["mean"] is None
    assert body["points"] == []
=== END AC history-empty-after-range ===

=== AC history-empty-start-after-end ===
Intent: With start later than end, a known currency whose points lie inside both dates still returns the empty summary with status 200.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

currency = "ZZL"
start = "2999-07-20"
end = "2999-07-10"

with db_session() as db:
    for d in ("2999-07-12", "2999-07-15", "2999-07-18"):
        db.rates.replace_rate(date=d, currency=currency, rate="6.5")

    client = web_client()
    response = client.get(f"/history/{currency}", params={"start": start, "end": end})
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 0
    assert body["min"] is None
    assert body["max"] is None
    assert body["mean"] is None
    assert body["points"] == []
=== END AC history-empty-start-after-end ===

=== AC history-empty-before-range ===
Intent: An end bound earlier than every stored point of a known currency returns the empty summary with status 200.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

currency = "ZZM"
end = "2999-01-01"

with db_session() as db:
    db.rates.replace_rate(date="2999-08-01", currency=currency, rate="8.5")

    client = web_client()
    response = client.get(f"/history/{currency}", params={"end": end})
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 0
    assert body["points"] == []
=== END AC history-empty-before-range ===

## User Acceptance

- None.

## Guardrails

- An empty period for a known currency is never a 404.
- Do not hardcode a currency or a date; the known currency is determined from stored rates.
