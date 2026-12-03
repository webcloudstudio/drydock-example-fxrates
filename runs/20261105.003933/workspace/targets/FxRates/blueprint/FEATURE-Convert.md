---
drydock_blueprint_id: e48f907d-8c3f-4989-acba-8ff64680fac0
drydock_core_id: e48f907d-8c3f-4989-acba-8ff64680fac0
---
# FEATURE: Convert

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Convert an amount between two currencies at GET /convert using exact decimals rounded half to even. |
| Depends On | FEATURE-EurBase.md, FEATURE-EffectiveDate.md, FEATURE-WebServer.md, DATABASE.md |
| Provides | GET /convert |
| Consumes | rates.cross_rate, rates.effective_date, app_server.validation |

## Purpose

Answer "how much of currency B is this amount of currency A" using the ECB rates on the effective date, with exact decimal arithmetic.

## Routes

| Route | Success | Errors |
|-------|---------|--------|
| `GET /convert?from=<code>&to=<code>&amount=<amount>[&date=<date>]` | 200 JSON body | 404 no publication on or before the date, or a non-EUR currency with no rate on the effective date; 422 missing required parameter, malformed amount, or malformed date |

Success body:

```text
{"date": <effective date>, "from": <code>, "to": <code>, "amount": <amount as given>, "rate": <rate>, "result": <result>}
```

## Behavior

- `from` is bound with a query alias, since `from` is a Python keyword. `from`, `to`, and `amount` are required, so a missing one gives 422 through FastAPI validation.
- `amount` uses the shared validator matching `[0-9]+(\.[0-9]+)?` as a string. It is echoed exactly as given, as a JSON string.
- `date` is optional and validated by the shared ISO date type. When it is omitted the latest publication is used; that default is verified by the ConvertLatest feature.
- The ratio and effective date come from `rates.cross_rate`. `RateNotFound` gives 404.
- `rate` is `rate(to) / rate(from)` rounded half to even to six decimals and written with exactly six decimals, as a JSON string.
- `result` is `amount * rate(to) / rate(from)` computed exactly from the stored rates, not from the rounded `rate`, rounded half to even to two decimals and written with exactly two decimals, as a JSON string. An amount of `0` gives `"0.00"` with the same rate as a non-zero amount.
- Identical `from` and `to` give `rate` `"1.000000"` and a result equal to the amount rounded half to even to two decimals.
- All arithmetic uses `decimal`. Rounding is applied only to the two output values.

## Programmatic Acceptance

=== AC convert-known-formula ===
Intent: The rate and result follow the source formula; expectations are derived from the fixture rates with Decimal at high precision, rounding only at the output, and the request date falls after the publication so the effective date differs from the requested one.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN, localcontext
from persistence.testing import db_session
from app_server.testing import web_client

published = "2994-01-09"
requested = "2994-01-10"
stored = {"ZZA": "1.0393", "ZZB": "160.99"}
amount = "100.5"
route = "/convert"

with db_session() as db:
    for code, text in stored.items():
        db.rates.replace_rate(date=published, currency=code, rate=text)

    client = web_client()
    response = client.get(route, params={"from": "ZZA", "to": "ZZB", "amount": amount, "date": requested})
    assert response.status_code == 200

    with localcontext() as ctx:
        ctx.prec = 60
        ratio = Decimal(stored["ZZB"]) / Decimal(stored["ZZA"])
        want_rate = ratio.quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
        exact = Decimal(amount) * Decimal(stored["ZZB"]) / Decimal(stored["ZZA"])
        want_result = exact.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)

    assert response.json() == {
        "date": published,
        "from": "ZZA",
        "to": "ZZB",
        "amount": amount,
        "rate": f"{want_rate:.6f}",
        "result": f"{want_result:.2f}",
    }
=== END AC convert-known-formula ===

=== AC convert-half-even ===
Intent: The result rounds half to even at two decimals; with both rates equal to one the result is the amount, and the amounts 0.125 and 0.135 are exact ties that round to different neighbours under half-even and half-up.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN, localcontext
from persistence.testing import db_session
from app_server.testing import web_client

published = "2994-02-09"
stored = {"ZZA": "1", "ZZB": "1"}
amounts = ["0.125", "0.135"]
route = "/convert"

with db_session() as db:
    for code, text in stored.items():
        db.rates.replace_rate(date=published, currency=code, rate=text)

    client = web_client()
    for amount in amounts:
        response = client.get(route, params={"from": "ZZA", "to": "ZZB", "amount": amount, "date": published})
        assert response.status_code == 200
        with localcontext() as ctx:
            ctx.prec = 60
            exact = Decimal(amount) * Decimal(stored["ZZB"]) / Decimal(stored["ZZA"])
            want = exact.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
        body = response.json()
        assert body["result"] == f"{want:.2f}"
        assert body["rate"] == "1.000000"
        assert body["amount"] == amount
=== END AC convert-half-even ===

=== AC convert-eur-base ===
Intent: EUR converts with an implicit rate of one in both directions; the expected rate and result come from the fixture rate with Decimal and half-even rounding.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN, localcontext
from persistence.testing import db_session
from app_server.testing import web_client

published = "2994-03-09"
stored = "161.77"
amount = "250.25"
route = "/convert"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZB", rate=stored)
    client = web_client()

    out = client.get(route, params={"from": "EUR", "to": "ZZB", "amount": amount, "date": published})
    assert out.status_code == 200
    with localcontext() as ctx:
        ctx.prec = 60
        to_rate = Decimal(stored) / Decimal(1)
        want_rate = to_rate.quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
        want_result = (Decimal(amount) * Decimal(stored) / Decimal(1)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    assert out.json()["rate"] == f"{want_rate:.6f}"
    assert out.json()["result"] == f"{want_result:.2f}"
    assert out.json()["date"] == published

    back = client.get(route, params={"from": "ZZB", "to": "EUR", "amount": amount, "date": published})
    assert back.status_code == 200
    with localcontext() as ctx:
        ctx.prec = 60
        back_rate = (Decimal(1) / Decimal(stored)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
        back_result = (Decimal(amount) * Decimal(1) / Decimal(stored)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    assert back.json()["rate"] == f"{back_rate:.6f}"
    assert back.json()["result"] == f"{back_result:.2f}"
=== END AC convert-eur-base ===

=== AC convert-same-currency ===
Intent: Converting a currency to itself gives rate 1.000000 and the amount rounded half to even to two decimals, for a stored currency and for EUR.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from persistence.testing import db_session
from app_server.testing import web_client

published = "2994-04-09"
amount = "12.345"
route = "/convert"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZA", rate="3.3333")
    client = web_client()
    want = Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)

    for code in ["ZZA", "EUR"]:
        response = client.get(route, params={"from": code, "to": code, "amount": amount, "date": published})
        assert response.status_code == 200
        body = response.json()
        assert body["rate"] == "1.000000"
        assert body["result"] == f"{want:.2f}"
        assert body["amount"] == amount
=== END AC convert-same-currency ===

=== AC convert-zero-amount ===
Intent: A zero amount gives result 0.00 with the same rate as a non-zero amount for the same currencies.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

published = "2994-05-09"
route = "/convert"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZA", rate="1.0393")
    db.rates.replace_rate(date=published, currency="ZZB", rate="160.99")
    client = web_client()

    base = {"from": "ZZA", "to": "ZZB", "date": published}
    nonzero = client.get(route, params={**base, "amount": "5"})
    zero = client.get(route, params={**base, "amount": "0"})
    assert nonzero.status_code == 200
    assert zero.status_code == 200
    assert zero.json()["rate"] == nonzero.json()["rate"]
    assert zero.json()["result"] == "0.00"
    assert zero.json()["amount"] == "0"
=== END AC convert-zero-amount ===

=== AC convert-not-found ===
Intent: A currency with no rate on the effective date, on either side, and a date before every publication each answer 404, never 422 or 200.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

published = "2994-06-09"
route = "/convert"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZA", rate="2")
    client = web_client()

    unknown_to = client.get(route, params={"from": "ZZA", "to": "ZZQ", "amount": "1", "date": published})
    assert unknown_to.status_code == 404
    unknown_from = client.get(route, params={"from": "ZZQ", "to": "ZZA", "amount": "1", "date": published})
    assert unknown_from.status_code == 404
    early = client.get(route, params={"from": "ZZA", "to": "EUR", "amount": "1", "date": "1900-01-01"})
    assert early.status_code == 404
=== END AC convert-not-found ===

=== AC convert-validation ===
Intent: A missing required parameter, a malformed amount, and a malformed date each answer 422; the currencies are valid so only the validation rule can produce the status.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from persistence.testing import db_session
from app_server.testing import web_client

published = "2994-07-09"
route = "/convert"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZA", rate="2")
    db.rates.replace_rate(date=published, currency="ZZB", rate="4")
    client = web_client()

    good = {"from": "ZZA", "to": "ZZB", "amount": "1", "date": published}
    assert client.get(route, params=good).status_code == 200

    for missing in ["from", "to", "amount"]:
        params = {k: v for k, v in good.items() if k != missing}
        assert client.get(route, params=params).status_code == 422, missing

    for bad_amount in ["abc", "1e5", "-5", "1.", ".5", ""]:
        params = {**good, "amount": bad_amount}
        assert client.get(route, params=params).status_code == 422, bad_amount

    for bad_date in ["2025-13-01", "2025-02-30", "nope"]:
        params = {**good, "date": bad_date}
        assert client.get(route, params=params).status_code == 422, bad_date
=== END AC convert-validation ===

## User Acceptance

- None.

## Guardrails

- Compute with `decimal` only; never use floating point.
- Compute `result` from the stored rates, not from the rounded `rate`.
- Round half to even only at the two output values.
- Echo `amount` exactly as given, as a JSON string.
- Do not hardcode a rate, a date, or a computed value.
