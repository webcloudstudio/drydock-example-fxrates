---
drydock_blueprint_id: dcebf4f3-25ec-4d8c-a04b-68d4132de6cf
drydock_core_id: dcebf4f3-25ec-4d8c-a04b-68d4132de6cf
---
# FEATURE: Rate Storage

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Store validated ECB rate entries as exact published text, replacing the stored rate for the same date and currency. |
| Depends On | DATABASE.md, FEATURE-EcbParser.md |
| Provides | rates.store_history |
| Consumes | ecb.parse_history, rates.replace_rate |

## Purpose

`rates.store_history(db, entries)` is the only write path from parsed ECB data into the `rates` table. It lives in `fxrates_app/rates.py`. It runs only after `ecb.parse_history` has validated the whole file, so it never sees a partial or rejected file.

## Interface

- `entries` is an iterable of `(date, currency, rate_text)` tuples. `N/A` values never appear in it, so nothing is stored for them.
- Each entry is written with `db.rates.replace_rate(date=..., currency=..., rate=...)`. The rate text is passed through unchanged. It is never converted to `float` or `Decimal` and never reformatted, so `0.943` stays `0.943` and `1.10` stays `1.10`.
- A rate already stored for the same `(date, currency)` is replaced. Loading the same entries twice leaves the table unchanged, and a changed value replaces the stored one.
- The return value is the tuple `(dates, rates)`: `dates` is the number of distinct dates in `entries`, and `rates` is the number of entries.

## Database Interface

- `FEATURE-RATE-001` — write: store a rate, replacing the stored one - supplies: `date`, `currency`, `rate` - returns: `id`, `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC rate-storage-exact-text ===
Intent: Entries are stored as the exact published text, including a trailing zero, and the returned counts match the distinct dates and entries supplied.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.rates import store_history

entries = [
    ("2999-08-02", "ZZP", "1.10"),
    ("2999-08-02", "ZZQ", "0.943"),
    ("2999-08-01", "ZZP", "160.0"),
]

with db_session() as db:
    result = store_history(db, entries)
    assert tuple(result) == (len({e[0] for e in entries}), len(entries))
    for d in {e[0] for e in entries}:
        expected = {c: r for dd, c, r in entries if dd == d}
        rows = db.rates.list_by_date(date=d)
        got = {row.currency: row.rate for row in rows}
        assert got == expected
        for row in rows:
            assert isinstance(row.rate, str)
=== END AC rate-storage-exact-text ===

=== AC rate-storage-reload-unchanged ===
Intent: Storing the same entries twice leaves exactly the same rows, so a reload is idempotent.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.rates import store_history

date = "2999-08-10"
entries = [(date, "ZZP", "2.5"), (date, "ZZQ", "3.75")]

with db_session() as db:
    store_history(db, entries)
    first = [(r.date, r.currency, r.rate) for r in db.rates.list_by_date(date=date)]
    total_before = len(db.rates.list_all())
    store_history(db, entries)
    second = [(r.date, r.currency, r.rate) for r in db.rates.list_by_date(date=date)]
    total_after = len(db.rates.list_all())
    assert first == second
    assert total_after == total_before
    assert len(second) == len(entries)
=== END AC rate-storage-reload-unchanged ===

=== AC rate-storage-replace-changed ===
Intent: A changed value for an existing date and currency replaces the stored value, and other currencies on that date are untouched.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.rates import store_history

date = "2999-08-20"
old = "5.5"
new = "5.6001"
other = "9.9"

with db_session() as db:
    store_history(db, [(date, "ZZP", old), (date, "ZZQ", other)])
    store_history(db, [(date, "ZZP", new)])
    got = {r.currency: r.rate for r in db.rates.list_by_date(date=date)}
    assert got == {"ZZP": new, "ZZQ": other}
=== END AC rate-storage-replace-changed ===

## User Acceptance

- None.

## Guardrails

- A rate is never stored as a floating point value and never reformatted.
- Writes go only through `db.rates.replace_rate`; no SQL and no driver import in this module.
- Nothing is written for an `N/A` value.
