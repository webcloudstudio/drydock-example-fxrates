---
drydock_blueprint_id: e805b1b4-91c6-4bd3-b39e-bd34a7bd179d
drydock_core_id: e805b1b4-91c6-4bd3-b39e-bd34a7bd179d
---
# FEATURE: Effective Date

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Resolve a requested date to the latest publication date on or before it, computed from rows read through the repository. |
| Depends On | FEATURE-WebServer.md, DATABASE.md |
| Provides | rates.effective_date |
| Consumes | rates.list_all, rates.list_by_date |

## Purpose

The ECB publishes on working days only. A request for date `D` uses the latest stored publication date on or before `D`. This feature provides the one function every date-based route and the conversion logic share, so the rule exists in one place.

## Interface

- Module: `fxrates_app/effective.py`.
- `effective_date(db, requested)` returns the latest stored publication date that is less than or equal to `requested`, as an ISO `YYYY-MM-DD` string, or `None` when no such date exists.
- `effective_date(db, None)` applies no upper bound and returns the latest stored publication date, or `None` when the store is empty.
- ISO dates compare correctly as strings. The caller maps `None` to HTTP 404.

## Behavior

- Dates come from rows read through `db.rates.list_all()`. No other store access is used, and no SQL is written.
- Nothing is cached between calls. A rate loaded after one call is visible to the next.
- The function performs no validation of `requested`. Route-level validators own the 422 rule.

## Database Interface

- `FEATURE-RATE-002` — read: list every stored rate - supplies: — - returns: `id`, `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC effective-date-on-or-before ===
Intent: A requested date resolves to the latest stored publication on or before it; the fixture has a gap between two publications so a weekend-style request falls back, an exact hit returns itself, and a later request returns the newest.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.effective import effective_date

first = "2998-06-03"
second = "2998-06-05"
in_gap = "2998-06-04"
after_all = "2998-06-30"

with db_session() as db:
    db.rates.replace_rate(date=first, currency="ZZA", rate="1.5")
    db.rates.replace_rate(date=second, currency="ZZA", rate="1.6")

    assert effective_date(db, first) == first
    assert effective_date(db, in_gap) == first
    assert effective_date(db, second) == second
    assert effective_date(db, after_all) == second
=== END AC effective-date-on-or-before ===

=== AC effective-date-none-before ===
Intent: A requested date earlier than every stored publication resolves to None, which callers map to 404.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.effective import effective_date

with db_session() as db:
    db.rates.replace_rate(date="2998-06-03", currency="ZZA", rate="1.5")
    assert effective_date(db, "1900-01-01") is None
=== END AC effective-date-none-before ===

=== AC effective-date-latest ===
Intent: With no upper bound the function returns the maximum stored date, derived here from the rows list_all returns, after a newer publication is added.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.effective import effective_date

def field(row, name):
    return row[name] if isinstance(row, dict) else getattr(row, name)

newest = "2998-07-01"

with db_session() as db:
    db.rates.replace_rate(date="2998-06-03", currency="ZZA", rate="1.5")
    db.rates.replace_rate(date=newest, currency="ZZA", rate="1.7")

    dates = [field(r, "date") for r in db.rates.list_all()]
    assert effective_date(db, None) == max(dates)
    assert effective_date(db, None) == newest
=== END AC effective-date-latest ===

=== AC effective-date-sees-new-load ===
Intent: The function reads the repository on every call, so a publication stored after an earlier call is visible to the next call.
Requires: executable=python3; scope=test

from persistence.testing import db_session
from fxrates_app.effective import effective_date

older = "2998-08-01"
newer = "2998-08-04"
request = "2998-08-09"

with db_session() as db:
    db.rates.replace_rate(date=older, currency="ZZA", rate="1.5")
    assert effective_date(db, request) == older
    db.rates.replace_rate(date=newer, currency="ZZA", rate="1.6")
    assert effective_date(db, request) == newer
=== END AC effective-date-sees-new-load ===

## User Acceptance

- None.

## Guardrails

- Reach the store only through `db.rates.<operation>(...)`; write no SQL and open no driver.
- Do not cache dates between calls.
- Do not hardcode a date or a count; every value comes from a query.
