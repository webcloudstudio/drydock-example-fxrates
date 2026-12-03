---
drydock_blueprint_id: 126d66de-1ea2-4fd8-9474-5c1bb5104568
drydock_core_id: 126d66de-1ea2-4fd8-9474-5c1bb5104568
---
# FEATURE: Fetch

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Implement `fxrates fetch` to download the ECB history archive, extract the CSV, and load it as `load` does. |
| Depends On | FEATURE-LoadCommand.md |
| Provides | fxrates fetch, fetch.download_archive |
| Consumes | fxrates load |

## Purpose

`fxrates_app/fetch.py` defines `download_archive() -> bytes`, the only code that touches the network. It fetches `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip` with standard-library `urllib` and a finite 60 second timeout. The `fetch` command calls it through the module attribute (`fetch.download_archive()`), so tests can replace it. It then reads `eurofxref-hist.csv` from the archive in memory with `zipfile`, decodes it, and passes the text to the shared pipeline `fxrates_app.loading.load_csv_text`. Stdout and exit statuses match `load`: `dates,rates` then `<dates>,<rates>` and exit 0; a rejected CSV exits 3. The command takes no arguments, so extra arguments are a usage error (exit 2).

## Programmatic Acceptance

=== AC fetch-success-stubbed ===
Intent: With the download replaced by a stub returning an in-memory zip, fetch loads the CSV, prints the counts derived from the fixture, and stores the rates as published text. No network is used.
Requires: executable=python3; scope=test

import csv
import io
import zipfile
from unittest import mock
from cli.testing import cli_runner
from persistence.testing import db_session

rows = {
    "2999-07-02": ["2.5", "N/A"],
    "2999-07-01": ["1.10", "7.0"],
}
currencies = ["ZZF", "ZZG"]

buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow(["Date"] + currencies + [""])
for dt, vals in rows.items():
    w.writerow([dt] + vals + [""])
zbuf = io.BytesIO()
with zipfile.ZipFile(zbuf, "w") as z:
    z.writestr("eurofxref-hist.csv", buf.getvalue())
payload = zbuf.getvalue()

with mock.patch("fxrates_app.fetch.download_archive", return_value=payload):
    code, out, err = cli_runner("fetch")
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

with db_session() as db:
    for dt, expected in stored.items():
        got = {r.currency: r.rate for r in db.rates.list_by_date(date=dt)}
        assert got == expected
=== END AC fetch-success-stubbed ===

=== AC fetch-calls-download-once ===
Intent: Fetch calls the replaceable download function exactly once and performs no other download.
Requires: executable=python3; scope=test

import csv
import io
import zipfile
from unittest import mock
from cli.testing import cli_runner

buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow(["Date", "ZZF", ""])
zbuf = io.BytesIO()
with zipfile.ZipFile(zbuf, "w") as z:
    z.writestr("eurofxref-hist.csv", buf.getvalue())

with mock.patch("fxrates_app.fetch.download_archive", return_value=zbuf.getvalue()) as stub:
    code, out, err = cli_runner("fetch")
assert code == 0
assert stub.call_count == 1
lines = out.splitlines()
assert lines[0] == "dates,rates"
assert lines[1] == f"{0},{0}"
=== END AC fetch-calls-download-once ===

=== AC fetch-usage-error ===
Intent: Fetch takes no arguments, so an extra argument is a usage error that exits 2 with nothing on stdout, without calling the download.
Requires: executable=python3; scope=test

from unittest import mock
from cli.testing import cli_runner

with mock.patch("fxrates_app.fetch.download_archive") as stub:
    code, out, err = cli_runner("fetch", "unexpected")
assert code == 2
assert out == ""
assert stub.call_count == 0
=== END AC fetch-usage-error ===

## User Acceptance

- None.

## Guardrails

- No test or acceptance criterion opens a network connection; the download is always stubbed.
- `download_archive` is the only code that touches the network.
- Fetch loads through the same validation pipeline as `load`.
