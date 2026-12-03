---
drydock_blueprint_id: aa8f89cd-8de6-43a6-baf8-29101529008d
drydock_core_id: aa8f89cd-8de6-43a6-baf8-29101529008d
---
# DATABASE: FxRates

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Persistence store and typed repository operations for the ECB euro reference rates. |
| Depends On | ARCHITECTURE.md |
| Provides | rates.replace_rate, rates.list_all, rates.list_by_date, rates.list_by_currency |
| Build Order | 1 |

## Persistence Boundary

| Boundary | Rule |
|----------|------|
| Raw storage access | Only the generated `persistence/` package reaches the store. |
| Caller dependency | Features depend on declared access patterns and their DTOs, not on schemas. |
| Implementation | Generated from this file at the DATABASE build step; never written by hand. |
| Rate representation | A rate is stored as the ECB's published text and is never converted to a floating point value. |

## Access Patterns

### FEATURE-RATE-001 — Store a rate, replacing the stored one

| Field | Value |
|-------|-------|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `rates.replace_rate` |
| Kind | upsert |
| Match | `date`, `currency` |
| Compatibility | unchanged |

Input: RatesReplaceRateInput

| Field | Type | Notes |
|-------|------|-------|
| date | TEXT | Publication date, YYYY-MM-DD |
| currency | TEXT | Three-letter currency code |
| rate | TEXT | Published rate text |

Output: RatesReplaceRateOutput

| Field | Type | Notes |
|-------|------|-------|
| id | INTEGER | |
| date | TEXT | |
| currency | TEXT | |
| rate | TEXT | |

### FEATURE-RATE-002 — List every stored rate

| Field | Value |
|-------|-------|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `rates.list_all` |
| Kind | list |
| Order | `date` asc, `currency` asc |
| Compatibility | unchanged |

Input: RatesListAllInput

| Field | Type | Notes |
|-------|------|-------|

Output: RatesListAllOutput

| Field | Type | Notes |
|-------|------|-------|
| id | INTEGER | |
| date | TEXT | |
| currency | TEXT | |
| rate | TEXT | |

### FEATURE-RATE-003 — List the rates published on a date

| Field | Value |
|-------|-------|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `rates.list_by_date` |
| Kind | list |
| Match | `date` |
| Order | `currency` asc |
| Compatibility | unchanged |

Input: RatesListByDateInput

| Field | Type | Notes |
|-------|------|-------|
| date | TEXT | Publication date, YYYY-MM-DD |

Output: RatesListByDateOutput

| Field | Type | Notes |
|-------|------|-------|
| id | INTEGER | |
| date | TEXT | |
| currency | TEXT | |
| rate | TEXT | |

### FEATURE-RATE-004 — List a currency's rates over a period

| Field | Value |
|-------|-------|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `rates.list_by_currency` |
| Kind | list |
| Match | `currency`, `date >= start_date`, `date <= end_date` |
| Order | `date` asc |
| Compatibility | unchanged |

Input: RatesListByCurrencyInput

| Field | Type | Notes |
|-------|------|-------|
| currency | TEXT | Three-letter currency code |
| start_date | TEXT | Optional inclusive lower bound |
| end_date | TEXT | Optional inclusive upper bound |

Output: RatesListByCurrencyOutput

| Field | Type | Notes |
|-------|------|-------|
| id | INTEGER | |
| date | TEXT | |
| currency | TEXT | |
| rate | TEXT | |

## Schemas

## `rates`

| Field | Type | Notes |
|-------|------|-------|
| id | INTEGER PK | Surrogate key |
| date | TEXT NOT NULL | Publication date, YYYY-MM-DD |
| currency | TEXT NOT NULL | Three-letter currency code |
| rate | TEXT NOT NULL | Rate exactly as published by the ECB |

- UNIQUE (date, currency)
- INDEX (currency, date)

## Migrations

Each relational change has one staged record in `migrations/MIGRATION-<AccessPatternId>.md`.
The record carries Alembic `upgrade`/`downgrade` snippets and progresses from `planned` to `built`
only when its DATABASE build story completes. Alembic records deployment application separately.

| Access Pattern | Revision | State |
|----------------|----------|-------|

## Config (.env)

| Key | Type | Required | Notes |
|-----|------|----------|-------|
| DATABASE_URL | string | No | SQLite file path, optionally prefixed `sqlite://`; takes precedence |
| DATABASE_PATH | string | No | SQLite file path used when DATABASE_URL is unset; default `data/app.db` |

## File Stores

| Store | Root dir | Notes |
|-------|----------|-------|

## External Services

| Service | Wrapper | Notes |
|---------|---------|-------|

## External Libraries

| Library | Ownership | Distribution | Consumer Contract |
|---------|-----------|--------------|-------------------|

## Programmatic Acceptance

=== AC rates-replace-rate ===
Intent: Upserting the same date and currency twice leaves one row holding the latest published text, read back through list_by_date.
Requires: executable=python3; scope=test

from persistence.testing import db_session


def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)


date = "2999-12-30"
currency = "ZZA"
first = "0.943"
second = "0.9430001"

with db_session() as db:
    out = db.rates.replace_rate(date=date, currency=currency, rate=first)
    assert field(out, "date") == date
    assert field(out, "currency") == currency
    assert field(out, "rate") == first

    rows = [r for r in db.rates.list_by_date(date=date) if field(r, "currency") == currency]
    assert len(rows) == 1
    assert field(rows[0], "rate") == first

    out = db.rates.replace_rate(date=date, currency=currency, rate=second)
    assert field(out, "rate") == second

    rows = [r for r in db.rates.list_by_date(date=date) if field(r, "currency") == currency]
    assert len(rows) == 1
    assert field(rows[0], "rate") == second
=== END AC rates-replace-rate ===

=== AC rates-list-all ===
Intent: list_all returns every stored rate ordered by date then currency; the criterion filters to its own rows because the store may hold other data.
Requires: executable=python3; scope=test

from persistence.testing import db_session


def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)


inserted = [
    ("2999-12-29", "ZZB", "2.5"),
    ("2999-12-28", "ZZB", "1.25"),
    ("2999-12-28", "ZZA", "3.75"),
]

with db_session() as db:
    for d, c, r in inserted:
        db.rates.replace_rate(date=d, currency=c, rate=r)

    keys = {(d, c) for d, c, _ in inserted}
    rows = db.rates.list_all()
    mine = [
        (field(r, "date"), field(r, "currency"), field(r, "rate"))
        for r in rows
        if (field(r, "date"), field(r, "currency")) in keys
    ]
    expected = sorted(inserted, key=lambda t: (t[0], t[1]))
    assert mine == expected
=== END AC rates-list-all ===

=== AC rates-list-by-date ===
Intent: list_by_date returns only the rates published on the requested date, ordered by currency ascending, and an empty list for a date with none.
Requires: executable=python3; scope=test

from persistence.testing import db_session


def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)


target = "2999-11-20"
other = "2999-11-21"
on_target = [("ZZC", "7.5"), ("ZZA", "1.5"), ("ZZB", "2.5")]

with db_session() as db:
    for c, r in on_target:
        db.rates.replace_rate(date=target, currency=c, rate=r)
    db.rates.replace_rate(date=other, currency="ZZA", rate="9.9")

    rows = db.rates.list_by_date(date=target)
    got = [(field(r, "date"), field(r, "currency"), field(r, "rate")) for r in rows]
    expected = sorted((target, c, r) for c, r in on_target)
    assert got == expected

    assert db.rates.list_by_date(date="2999-11-22") == []
=== END AC rates-list-by-date ===

=== AC rates-list-by-currency ===
Intent: list_by_currency filters by currency and by inclusive optional date bounds and orders by date ascending; fixtures span the bounds so each filter changes the result.
Requires: executable=python3; scope=test

from persistence.testing import db_session


def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)


currency = "ZZD"
points = [
    ("2999-10-05", "1.5"),
    ("2999-10-01", "1.1"),
    ("2999-10-03", "1.3"),
    ("2999-10-04", "1.4"),
]
start = "2999-10-03"
end = "2999-10-04"

with db_session() as db:
    for d, r in points:
        db.rates.replace_rate(date=d, currency=currency, rate=r)
    db.rates.replace_rate(date="2999-10-03", currency="ZZE", rate="8.8")

    def run(**kwargs):
        rows = db.rates.list_by_currency(currency=currency, **kwargs)
        return [(field(r, "date"), field(r, "rate")) for r in rows]

    ordered = sorted(points)
    assert run() == ordered
    assert run(start_date=start) == [p for p in ordered if p[0] >= start]
    assert run(end_date=end) == [p for p in ordered if p[0] <= end]
    assert run(start_date=start, end_date=end) == [p for p in ordered if start <= p[0] <= end]
    assert run(start_date=end, end_date=start) == []
=== END AC rates-list-by-currency ===

## User Acceptance

- None.

## Guardrails

- Rates are stored as the ECB's published text and are never stored as a floating point value.
- Application code reaches the store only through `db.rates.<operation>(...)` on the generated persistence package.
- Initialization creates missing tables and indexes and never drops tables, deletes records, or migrates existing tables.
