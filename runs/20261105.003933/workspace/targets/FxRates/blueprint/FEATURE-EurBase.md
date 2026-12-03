---
drydock_blueprint_id: 167327e2-3317-4ec4-9e71-e5383b6b323b
drydock_core_id: 167327e2-3317-4ec4-9e71-e5383b6b323b
---
# FEATURE: EUR Base

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Provide exact cross-rate computation between any two currencies with EUR as the implicit base of 1. |
| Depends On | FEATURE-EffectiveDate.md, DATABASE.md |
| Provides | rates.cross_rate |
| Consumes | rates.effective_date, rates.list_by_date |

## Purpose

Every stored rate is units of a currency per euro, and EUR itself has the implicit rate 1. The conversion route needs the exact ratio between any two currencies on the effective date. This feature owns that arithmetic so rounding happens only at the output boundary.

## Interface

- Module: `fxrates_app/crossrate.py`.
- `RateNotFound` is an exception class raised when the rates cannot be determined.
- `CrossRate` is an immutable record with the fields `date` (effective date string), `from_rate` (Decimal), `to_rate` (Decimal), and `ratio` (Decimal, equal to `to_rate / from_rate`, unrounded).
- `cross_rate(db, from_code, to_code, date)` returns a `CrossRate`. `date` is a requested date string, or `None` for the latest publication.

## Behavior

- The effective date comes from `rates.effective_date(db, date)`. When it is `None`, raise `RateNotFound`.
- Rates on the effective date are read through `db.rates.list_by_date(date=effective)` and parsed with `Decimal(stored_text)`. Floating point is never used.
- `EUR` has the implicit rate `Decimal(1)` and need not be stored. Any other currency with no rate on the effective date raises `RateNotFound`.
- When `from_code` equals `to_code` the ratio is exactly 1, for EUR and for any currency that has a rate.
- The ratio is computed with the `decimal` module at a precision high enough that rounding to six decimals and the product with an amount are exact for ECB data. No rounding is applied here; the caller rounds half to even at the output boundary.

## Database Interface

- `FEATURE-RATE-003` — read: list the rates published on a date - supplies: `date` - returns: `id`, `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC eur-base-ratio ===
Intent: The ratio is rate(to) divided by rate(from) computed exactly from stored text, and the returned rates and effective date are the ones read from the store; a non-terminating ratio checks the precision to twelve places.
Requires: executable=python3; scope=test

from decimal import Decimal, localcontext
from persistence.testing import db_session
from fxrates_app.crossrate import cross_rate

published = "2995-02-09"
requested = "2995-02-10"
stored = {"ZZA": "3", "ZZB": "5.5"}

with db_session() as db:
    for code, text in stored.items():
        db.rates.replace_rate(date=published, currency=code, rate=text)

    result = cross_rate(db, "ZZA", "ZZB", requested)
    assert result.date == published
    assert isinstance(result.ratio, Decimal)
    assert result.from_rate == Decimal(stored["ZZA"])
    assert result.to_rate == Decimal(stored["ZZB"])

    with localcontext() as ctx:
        ctx.prec = 60
        want = Decimal(stored["ZZB"]) / Decimal(stored["ZZA"])
        places = Decimal("1e-12")
        assert result.ratio.quantize(places) == want.quantize(places)
=== END AC eur-base-ratio ===

=== AC eur-base-implicit-one ===
Intent: EUR is the base with an implicit rate of 1 in either direction, so converting from EUR gives the other rate and converting to EUR gives its reciprocal.
Requires: executable=python3; scope=test

from decimal import Decimal, localcontext
from persistence.testing import db_session
from fxrates_app.crossrate import cross_rate

published = "2995-03-09"
code = "ZZA"
text = "4"

with db_session() as db:
    db.rates.replace_rate(date=published, currency=code, rate=text)

    out = cross_rate(db, "EUR", code, published)
    assert out.from_rate == Decimal(1)
    assert out.to_rate == Decimal(text)
    assert out.ratio == Decimal(text) / Decimal(1)

    back = cross_rate(db, code, "EUR", published)
    assert back.from_rate == Decimal(text)
    assert back.to_rate == Decimal(1)
    with localcontext() as ctx:
        ctx.prec = 60
        want = Decimal(1) / Decimal(text)
        places = Decimal("1e-12")
        assert back.ratio.quantize(places) == want.quantize(places)
=== END AC eur-base-implicit-one ===

=== AC eur-base-same-currency ===
Intent: Identical from and to currencies give an exact ratio of 1, both for EUR and for a stored currency.
Requires: executable=python3; scope=test

from decimal import Decimal
from persistence.testing import db_session
from fxrates_app.crossrate import cross_rate

published = "2995-04-09"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZA", rate="7.123")

    same_stored = cross_rate(db, "ZZA", "ZZA", published)
    assert same_stored.ratio == Decimal(1)

    same_base = cross_rate(db, "EUR", "EUR", published)
    assert same_base.ratio == Decimal(1)
=== END AC eur-base-same-currency ===

=== AC eur-base-not-found ===
Intent: A non-EUR currency with no rate on the effective date, and a date before every publication, each raise RateNotFound, which the route maps to 404.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.crossrate import cross_rate, RateNotFound

published = "2995-05-09"

with db_session() as db:
    db.rates.replace_rate(date=published, currency="ZZA", rate="2")

    for from_code, to_code in [("ZZA", "ZZQ"), ("ZZQ", "ZZA"), ("EUR", "ZZQ")]:
        try:
            cross_rate(db, from_code, to_code, published)
        except RateNotFound:
            pass
        else:
            raise AssertionError((from_code, to_code))

    try:
        cross_rate(db, "ZZA", "EUR", "1900-01-01")
    except RateNotFound:
        pass
    else:
        raise AssertionError("no publication")
=== END AC eur-base-not-found ===

=== AC eur-base-latest ===
Intent: A date of None uses the latest publication, here a newer fixture date whose rates differ from an older date's so the wrong choice would change the ratio.
Requires: executable=python3; scope=test

from decimal import Decimal
from persistence.testing import db_session
from fxrates_app.crossrate import cross_rate

older = "2995-06-01"
newer = "2995-06-02"

with db_session() as db:
    db.rates.replace_rate(date=older, currency="ZZA", rate="2")
    db.rates.replace_rate(date=newer, currency="ZZA", rate="8")

    out = cross_rate(db, "EUR", "ZZA", None)
    assert out.date == newer
    assert out.ratio == Decimal("8")
=== END AC eur-base-latest ===

## User Acceptance

- None.

## Guardrails

- Use the `decimal` module only; never use floating point for rates or ratios.
- Apply no rounding in this module; rounding belongs to the caller at the output boundary.
- Reach the store only through `db.rates.<operation>(...)`; write no SQL.
- Do not hardcode a rate, a date, or a computed value.
