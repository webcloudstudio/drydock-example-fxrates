---
drydock_blueprint_id: 92129ff9-b18f-4537-901c-8f7ab2ed3548
drydock_core_id: 92129ff9-b18f-4537-901c-8f7ab2ed3548
---
# FEATURE: Request Validation

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Verify that the rates, convert and history routes refuse malformed requests with 422 and unknown currencies with 404. |
| Depends On | FEATURE-RatesByDate.md, FEATURE-Convert.md, FEATURE-History.md |
| Consumes | GET /rates/{date}, GET /convert, GET /history/{code}, app_server.validation |

## Purpose

This integration story proves that every route uses the shared validators in `app_server.validation` and that validation and not-found conditions are kept distinct across the API.

## Rules

- A malformed date, or a well-formed date that is not a real calendar day, in a path or query gives 422.
- A malformed or missing `amount` on `/convert` gives 422.
- A missing required query parameter (`from`, `to`, `amount`) gives 422.
- An unknown currency gives 404, never 422.
- A request for a date before the first publication gives 404.
- No status code from the earlier stories is weakened.

## Database Interface

- None — persistence is owned by FEATURE-History.md.

## Programmatic Acceptance

=== AC validation-malformed-dates ===
Intent: Path and query dates that are malformed or not real calendar days give 422 on all three routes.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
for bad in ("2025-13-01", "2025-02-30", "not-a-date", "2025-1-5"):
    assert client.get(f"/rates/{bad}").status_code == 422
    assert client.get("/convert", params={"from": "USD", "to": "GBP", "amount": "1", "date": bad}).status_code == 422
    assert client.get("/history/USD", params={"start": bad}).status_code == 422
    assert client.get("/history/USD", params={"end": bad}).status_code == 422
=== END AC validation-malformed-dates ===

=== AC validation-convert-parameters ===
Intent: A malformed amount and each missing required query parameter give 422.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
full = {"from": "USD", "to": "GBP", "amount": "1"}
for bad_amount in ("abc", "-1", "1.", ".5", "1e3", ""):
    params = dict(full, amount=bad_amount)
    assert client.get("/convert", params=params).status_code == 422
for missing in ("from", "to", "amount"):
    params = {k: v for k, v in full.items() if k != missing}
    assert client.get("/convert", params=params).status_code == 422
=== END AC validation-convert-parameters ===

=== AC validation-unknown-currency-is-404 ===
Intent: An unknown currency gives 404 and not 422 on /convert and /history; a seeded publication on the requested date ensures the 404 comes from the missing currency and not from a missing date.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

known = "ZZW"
unknown = "ZZX"
published = "2999-02-01"

with db_session() as db:
    db.rates.replace_rate(date=published, currency=known, rate="2.5")

    client = web_client()
    ok = client.get("/convert", params={"from": known, "to": "EUR", "amount": "1", "date": published})
    assert ok.status_code == 200
    to_unknown = client.get("/convert", params={"from": known, "to": unknown, "amount": "1", "date": published})
    assert to_unknown.status_code == 404
    from_unknown = client.get("/convert", params={"from": unknown, "to": known, "amount": "1", "date": published})
    assert from_unknown.status_code == 404
    assert client.get(f"/history/{unknown}").status_code == 404
=== END AC validation-unknown-currency-is-404 ===

=== AC validation-date-before-first-publication ===
Intent: A request for a date earlier than every stored publication gives 404 and not 422, on /rates and /convert.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
early = "0001-01-01"
assert client.get(f"/rates/{early}").status_code == 404
assert client.get("/convert", params={"from": "EUR", "to": "USD", "amount": "1", "date": early}).status_code == 404
=== END AC validation-date-before-first-publication ===

## User Acceptance

- None.

## Guardrails

- FastAPI's request validation produces 422; do not hand-roll a different status for malformed input.
- Do not change a 404 into a 422 or the reverse to make a check pass.
