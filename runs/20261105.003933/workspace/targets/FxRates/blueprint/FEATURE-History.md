---
drydock_blueprint_id: 3b2b72a9-63f9-45c2-b487-aff71205c518
drydock_core_id: 3b2b72a9-63f9-45c2-b487-aff71205c518
---
# FEATURE: History

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Summarize a currency's stored rates over an optional period with minimum, maximum and mean. |
| Depends On | FEATURE-WebServer.md, DATABASE.md |
| Provides | GET /history/{code} |
| Consumes | rates.list_by_currency, app_server.validation |

## Purpose

`GET /history/{code}[?start=<date>][&end=<date>]` returns the stored rates of one currency for the publication dates from `start` through `end` inclusive, ascending, with count, minimum, maximum and mean.

## Response

```json
{"currency": "<code>", "base": "EUR", "count": 0, "min": null, "max": null, "mean": null, "points": [{"date": "<date>", "rate": "<stored text>"}]}
```

- `points` is ascending by date; each `rate` is the stored text.
- `min` and `max` are the stored text of the smallest and largest rate by Decimal value.
- `mean` is the exact Decimal mean of the point rates, rounded half to even to six decimals and written with exactly six decimals, as a string.
- Both bounds are optional and inclusive.
- A malformed `start` or `end`, including a date that is not a real calendar day, gives 422 through the shared validators in `app_server.validation`.
- The empty history and the unknown currency are owned by `FEATURE-HistoryEmpty.md` and `FEATURE-HistoryUnknown.md`; this specification covers the populated summary.

## Database Interface

- `FEATURE-RATE-004` — read: list a currency's rates over a period - supplies: `currency`, `start_date`, `end_date` - returns: `id`, `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC history-full-range ===
Intent: Without bounds the history lists every stored point of the currency ascending, with min and max taken by value but returned as stored text and the mean computed exactly; the seed rates differ in text form so value order differs from text order.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from persistence.testing import db_session
from app_server.testing import web_client

currency = "ZZH"
seeded = [
    ("2999-03-03", "1.10"),
    ("2999-03-01", "9.5"),
    ("2999-03-05", "10.25"),
    ("2999-03-02", "1.2"),
    ("2999-03-04", "1.05"),
]

with db_session() as db:
    for d, r in seeded:
        db.rates.replace_rate(date=d, currency=currency, rate=r)

    client = web_client()
    response = client.get(f"/history/{currency}", params={"start": "2999-03-01", "end": "2999-03-05"})
    assert response.status_code == 200
    body = response.json()

    ordered = sorted(seeded)
    values = [Decimal(r) for _, r in ordered]
    mean = (sum(values) / len(values)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
    assert body["currency"] == currency
    assert body["count"] == len(ordered)
    assert body["min"] == min(ordered, key=lambda p: Decimal(p[1]))[1]
    assert body["max"] == max(ordered, key=lambda p: Decimal(p[1]))[1]
    assert body["mean"] == f"{mean:.6f}"
    assert body["points"] == [{"date": d, "rate": r} for d, r in ordered]
=== END AC history-full-range ===

=== AC history-bounds-inclusive ===
Intent: start and end are inclusive and each can be given alone; the expected points are filtered from the seeded inputs by the same comparison.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

currency = "ZZI"
seeded = [
    ("2999-04-01", "2.1"),
    ("2999-04-02", "2.2"),
    ("2999-04-03", "2.3"),
    ("2999-04-04", "2.4"),
]
start = "2999-04-02"
end = "2999-04-03"

with db_session() as db:
    for d, r in seeded:
        db.rates.replace_rate(date=d, currency=currency, rate=r)

    client = web_client()

    both = client.get(f"/history/{currency}", params={"start": start, "end": end})
    assert both.status_code == 200
    expected = [p for p in sorted(seeded) if start <= p[0] <= end]
    assert both.json()["points"] == [{"date": d, "rate": r} for d, r in expected]
    assert both.json()["count"] == len(expected)

    only_start = client.get(f"/history/{currency}", params={"start": start})
    assert only_start.status_code == 200
    expected = [p for p in sorted(seeded) if p[0] >= start]
    assert only_start.json()["points"] == [{"date": d, "rate": r} for d, r in expected]

    only_end = client.get(f"/history/{currency}", params={"end": end})
    assert only_end.status_code == 200
    expected = [p for p in sorted(seeded) if p[0] <= end]
    assert only_end.json()["points"] == [{"date": d, "rate": r} for d, r in expected]
=== END AC history-bounds-inclusive ===

=== AC history-mean-half-even ===
Intent: The mean is rounded half to even to six decimals from the exact value; two seeded rates whose mean ends in a tie at the seventh decimal exercise the half-even rule, and the expectation is derived with Decimal.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from persistence.testing import db_session
from app_server.testing import web_client

currency = "ZZJ"
seeded = [("2999-05-01", "1.000001"), ("2999-05-02", "1.000002")]

with db_session() as db:
    for d, r in seeded:
        db.rates.replace_rate(date=d, currency=currency, rate=r)

    client = web_client()
    response = client.get(f"/history/{currency}")
    assert response.status_code == 200
    body = response.json()

    values = [Decimal(r) for _, r in seeded]
    mean = (sum(values) / len(values)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
    assert body["count"] == len(seeded)
    assert body["mean"] == f"{mean:.6f}"
=== END AC history-mean-half-even ===

=== AC history-malformed-bounds ===
Intent: A malformed start, a malformed end, and a well-formed date that is not a real calendar day each give 422.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
assert client.get("/history/USD", params={"start": "2025-01-31-x"}).status_code == 422
assert client.get("/history/USD", params={"end": "not-a-date"}).status_code == 422
assert client.get("/history/USD", params={"start": "2025-02-30"}).status_code == 422
=== END AC history-malformed-bounds ===

## User Acceptance

- None.

## Guardrails

- Never use floating point; min and max are chosen by Decimal value but returned as stored text.
- Read rates only through `db.rates.list_by_currency`; do not issue SQL.
- Do not hardcode a rate, a date or a count; every value comes from the store.
