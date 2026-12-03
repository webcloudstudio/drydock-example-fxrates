---
drydock_blueprint_id: 913638ab-70f7-47d0-9148-e03b3e1c96ca
drydock_core_id: 913638ab-70f7-47d0-9148-e03b3e1c96ca
---
# FEATURE: History Unknown Currency

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Refuse a history request for a currency that has no stored rate at all. |
| Depends On | FEATURE-History.md |
| Consumes | GET /history/{code} |

## Purpose

A `GET /history/{code}` for a currency with no stored rate at all responds 404. This includes `EUR`, which has an implicit rate but no stored rows, and a currency such as `HRK` whose published values were all `N/A` so nothing was stored.

## Behavior

- No stored row for the currency: 404, whatever the `start` and `end` bounds.
- A currency with stored rates but none in the requested range is not a 404; it returns the empty history owned by `FEATURE-HistoryEmpty.md`.
- A malformed bound still gives 422.

## Database Interface

- None — persistence is owned by FEATURE-History.md.

## Programmatic Acceptance

=== AC history-unknown-currency ===
Intent: A currency code that nothing has stored gives 404, with and without bounds.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
code = "ZZU"
assert client.get(f"/history/{code}").status_code == 404
assert client.get(f"/history/{code}", params={"start": "2999-01-01", "end": "2999-12-31"}).status_code == 404
=== END AC history-unknown-currency ===

=== AC history-eur-not-found ===
Intent: EUR is the base with an implicit rate and no stored rows, so its history is 404.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
assert client.get("/history/EUR").status_code == 404
=== END AC history-eur-not-found ===

=== AC history-known-out-of-range-not-404 ===
Intent: A currency that has stored rates outside the requested range is not unknown: the response is 200, which separates the 404 rule from the empty-period rule.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

currency = "ZZV"

with db_session() as db:
    db.rates.replace_rate(date="2999-09-01", currency=currency, rate="1.5")

    client = web_client()
    assert client.get(f"/history/{currency}").status_code == 200
    assert client.get(f"/history/{currency}", params={"start": "2999-12-31"}).status_code == 200
=== END AC history-known-out-of-range-not-404 ===

## User Acceptance

- None.

## Guardrails

- Decide existence from stored rows only; never special-case a currency code in application code.
- The 404 status is the contract; the error body is not compared.
