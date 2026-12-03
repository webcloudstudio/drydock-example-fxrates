---
drydock_blueprint_id: 37ea3347-1f09-4dfb-a48f-23646ee791f9
drydock_core_id: 37ea3347-1f09-4dfb-a48f-23646ee791f9
---
# FEATURE: Convert Latest

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Convert an amount on the latest publication date when the request carries no date. |
| Depends On | FEATURE-Convert.md, FEATURE-EurBase.md |
| Consumes | GET /convert |

## Purpose

When `GET /convert` is called without `date`, the conversion uses the latest publication date stored. The response `date` field carries that date. The rate, the result, the rounding and the error statuses are those of `FEATURE-Convert.md`.

## Behavior

- No `date` parameter: the effective date is the latest stored publication date.
- The `date` field in the body is that latest date.
- When the store holds no rates, the response is 404.
- A non-EUR currency with no rate on the latest date gives 404.
- A missing required parameter or a malformed `amount` still gives 422.

## Database Interface

- None — persistence is owned by FEATURE-EurBase.md.

## Programmatic Acceptance

=== AC convert-latest-uses-latest-date ===
Intent: Without a date, /convert reports the latest stored publication date and computes rate and result from that date's stored rates; the far-future fixture date makes it the latest, and the expectation is derived from the seeded inputs with Decimal.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from persistence.testing import db_session
from app_server.testing import web_client

latest = "2999-12-31"
earlier = "2999-12-30"
from_code = "ZZA"
to_code = "ZZB"
from_rate = "3"
to_rate = "7"
amount = "10.05"

with db_session() as db:
    db.rates.replace_rate(date=earlier, currency=from_code, rate="5")
    db.rates.replace_rate(date=earlier, currency=to_code, rate="11")
    db.rates.replace_rate(date=latest, currency=from_code, rate=from_rate)
    db.rates.replace_rate(date=latest, currency=to_code, rate=to_rate)

    client = web_client()
    response = client.get("/convert", params={"from": from_code, "to": to_code, "amount": amount})
    assert response.status_code == 200
    body = response.json()

    exact = Decimal(to_rate) / Decimal(from_rate)
    rate = exact.quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
    result = (Decimal(amount) * Decimal(to_rate) / Decimal(from_rate)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_EVEN
    )
    assert body["date"] == latest
    assert body["from"] == from_code
    assert body["to"] == to_code
    assert body["amount"] == amount
    assert body["rate"] == f"{rate:.6f}"
    assert body["result"] == f"{result:.2f}"
=== END AC convert-latest-uses-latest-date ===

=== AC convert-latest-eur-leg ===
Intent: Converting from EUR without a date uses the implicit rate 1 on the latest publication date; the expectation is derived from the seeded rate with Decimal.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from persistence.testing import db_session
from app_server.testing import web_client

latest = "2999-12-31"
to_code = "ZZB"
to_rate = "7.3"
amount = "100"

with db_session() as db:
    db.rates.replace_rate(date=latest, currency=to_code, rate=to_rate)

    client = web_client()
    response = client.get("/convert", params={"from": "EUR", "to": to_code, "amount": amount})
    assert response.status_code == 200
    body = response.json()

    rate = (Decimal(to_rate) / Decimal(1)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
    result = (Decimal(amount) * Decimal(to_rate)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    assert body["date"] == latest
    assert body["rate"] == f"{rate:.6f}"
    assert body["result"] == f"{result:.2f}"
=== END AC convert-latest-eur-leg ===

=== AC convert-latest-validation ===
Intent: Omitting the date does not relax parameter validation: a missing amount and a malformed amount both give 422.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
missing = client.get("/convert", params={"from": "USD", "to": "GBP"})
assert missing.status_code == 422
malformed = client.get("/convert", params={"from": "USD", "to": "GBP", "amount": "abc"})
assert malformed.status_code == 422
=== END AC convert-latest-validation ===

## User Acceptance

- None.

## Guardrails

- Never use floating point; compute with `decimal` and round half to even only at the output boundary.
- The empty-store 404 is covered by the project's own pytest suite against an isolated initialized store, never by deleting data from the configured working database.
- Do not hardcode a date or a rate; the latest date comes from the store.
