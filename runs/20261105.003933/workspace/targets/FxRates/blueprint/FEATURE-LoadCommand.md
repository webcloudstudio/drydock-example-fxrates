---
drydock_blueprint_id: 2d0370be-6c59-4481-a3c1-d65842ec1fa2
drydock_core_id: 2d0370be-6c59-4481-a3c1-d65842ec1fa2
---
# FEATURE: Load Command

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Implement `fxrates load <csv>` to validate and store an ECB history file and report the stored counts. |
| Depends On | FEATURE-CliEntry.md, FEATURE-Init.md, FEATURE-RateStorage.md, FEATURE-EcbParser.md |
| Provides | fxrates load |
| Consumes | ecb.parse_history, rates.store_history, persistence.open_database, cli.main |

## Purpose

`fxrates load <csv>` reads an ECB history file, validates the whole file, and stores it in one pass. The shared pipeline is `fxrates_app/loading.py: load_csv_text(text) -> (dates, rates)`. It opens the store with `open_database(database_dsn())`, calls `ecb.parse_history`, then `rates.store_history`, and closes the database. It raises `RejectedFile` for an invalid file. `fxrates fetch` reuses it. The command registers itself in the CLI registry from `cli-entry`.

## Behavior

- Success: stdout is the line `dates,rates` followed by the line `<dates>,<rates>`, and the exit status is 0. The counts are those returned by `store_history`.
- A file with a valid header and no data rows prints `0,0` and exits 0.
- A rejected file (wrong field count, invalid or repeated date, invalid value) exits 3, prints nothing to stdout, writes one diagnostic line to stderr, and stores nothing.
- A wrong argument count is a usage error and exits 2.

## Database Interface

- None — persistence is owned by FEATURE-RateStorage.md.

## Programmatic Acceptance

=== AC load-valid-file ===
Intent: Loading a valid file prints the header line and the counts derived from the fixture, stores every non-N/A rate as published text, and stores nothing for N/A.
Requires: executable=python3; scope=test

import csv
import os
import tempfile
from cli.testing import cli_runner
from persistence.testing import db_session

rows = {
    "2999-09-02": ["1.5", "N/A"],
    "2999-09-01": ["1.25", "160.0"],
}
currencies = ["ZZU", "ZZV"]

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "hist.csv")
    with open(p, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Date"] + currencies + [""])
        for dt, vals in rows.items():
            w.writerow([dt] + vals + [""])
    code, out, err = cli_runner("load", p)
    assert code == 0

stored = {
    dt: {c: v for c, v in zip(currencies, vals) if v != "N/A"}
    for dt, vals in rows.items()
}
n_dates = len([dt for dt, m in stored.items() if m])
n_rates = sum(len(m) for m in stored.values())
lines = out.splitlines()
assert lines[0] == "dates,rates"
assert lines[1] == f"{n_dates},{n_rates}"
assert len(lines) == 2

with db_session() as db:
    for dt, expected in stored.items():
        got = {r.currency: r.rate for r in db.rates.list_by_date(date=dt)}
        assert got == expected
=== END AC load-valid-file ===

=== AC load-twice-unchanged ===
Intent: Loading the same file twice reports the same counts both times and leaves the stored rows unchanged.
Requires: executable=python3; scope=test

import csv
import os
import tempfile
from cli.testing import cli_runner
from persistence.testing import db_session

dt = "2999-09-05"
vals = {"ZZU": "3.5", "ZZV": "4.25"}

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "hist.csv")
    with open(p, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Date"] + list(vals) + [""])
        w.writerow([dt] + list(vals.values()) + [""])
    code1, out1, err1 = cli_runner("load", p)
    assert code1 == 0
    with db_session() as db:
        before = [(r.currency, r.rate) for r in db.rates.list_by_date(date=dt)]
        total_before = len(db.rates.list_all())
    code2, out2, err2 = cli_runner("load", p)
    assert code2 == 0
    assert out1 == out2
    with db_session() as db:
        after = [(r.currency, r.rate) for r in db.rates.list_by_date(date=dt)]
        total_after = len(db.rates.list_all())
    assert before == after
    assert total_before == total_after
    assert dict(after) == vals
=== END AC load-twice-unchanged ===

=== AC load-header-only ===
Intent: A file with a valid header and no data rows loads successfully and reports zero dates and zero rates.
Requires: executable=python3; scope=test

import csv
import os
import tempfile
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "hist.csv")
    with open(p, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Date", "ZZU", ""])
    code, out, err = cli_runner("load", p)
    assert code == 0

lines = out.splitlines()
assert lines[0] == "dates,rates"
assert lines[1] == f"{0},{0}"
assert len(lines) == 2
=== END AC load-header-only ===

=== AC load-rejected-file ===
Intent: A file with a valid first row and an invalid rate on a later row exits 3, prints nothing to stdout, and stores nothing, including the valid first row.
Requires: executable=python3; scope=test

import csv
import os
import tempfile
from cli.testing import cli_runner
from persistence.testing import db_session

good_date = "2999-09-12"
bad_date = "2999-09-11"

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "hist.csv")
    with open(p, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Date", "ZZU", ""])
        w.writerow([good_date, "1.5", ""])
        w.writerow([bad_date, "1.0x", ""])
    code, out, err = cli_runner("load", p)
    assert code == 3
    assert out == ""

with db_session() as db:
    assert db.rates.list_by_date(date=good_date) == []
    assert db.rates.list_by_date(date=bad_date) == []
=== END AC load-rejected-file ===

=== AC load-repeated-date-rejected ===
Intent: A file that repeats a date is rejected with exit 3 and stores nothing.
Requires: executable=python3; scope=test

import csv
import os
import tempfile
from cli.testing import cli_runner
from persistence.testing import db_session

dt = "2999-09-15"

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "hist.csv")
    with open(p, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Date", "ZZU", ""])
        w.writerow([dt, "1.5", ""])
        w.writerow([dt, "1.6", ""])
    code, out, err = cli_runner("load", p)
    assert code == 3
    assert out == ""

with db_session() as db:
    assert db.rates.list_by_date(date=dt) == []
=== END AC load-repeated-date-rejected ===

=== AC load-usage-error ===
Intent: Running load with no file argument is a usage error that exits 2 with nothing on stdout.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("load")
assert code == 2
assert out == ""
=== END AC load-usage-error ===

## User Acceptance

- None.

## Guardrails

- A rejected file changes nothing: the whole file is validated before the first write.
- A failing command writes nothing to stdout and one diagnostic line to stderr.
- The command opens the store without initializing it.
