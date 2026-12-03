---
drydock_blueprint_id: 5112ea93-1d6b-49cf-9e59-0379796f95b9
drydock_core_id: 5112ea93-1d6b-49cf-9e59-0379796f95b9
---
# FEATURE: Fetch Failure

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | A failed or unusable download makes `fxrates fetch` exit 1 and leave every stored rate unchanged. |
| Depends On | FEATURE-Fetch.md |
| Provides | fxrates fetch failure handling |
| Consumes | fetch.download_archive |

## Purpose

If `fetch.download_archive` raises any exception, or the bytes are not a valid zip archive, or the archive lacks `eurofxref-hist.csv`, or the member cannot be decoded, `fxrates fetch` exits 1, prints nothing to stdout, and writes one diagnostic line to stderr. No write happens in these cases. An archive whose CSV is invalid is a rejected file and exits 3, as `load` does, with nothing stored.

## Programmatic Acceptance

=== AC fetch-download-raises ===
Intent: When the download raises, fetch exits 1, prints nothing to stdout, and every stored rate is unchanged.
Requires: executable=python3; scope=test

from unittest import mock
from cli.testing import cli_runner
from persistence.testing import db_session

with db_session() as db:
    db.rates.replace_rate(date="2999-06-01", currency="ZZH", rate="4.40")
    before = [(r.date, r.currency, r.rate) for r in db.rates.list_all()]

with mock.patch("fxrates_app.fetch.download_archive", side_effect=OSError("offline")):
    code, out, err = cli_runner("fetch")
assert code == 1
assert out == ""

with db_session() as db:
    after = [(r.date, r.currency, r.rate) for r in db.rates.list_all()]
assert before == after
=== END AC fetch-download-raises ===

=== AC fetch-bad-archive ===
Intent: Bytes that are not a zip archive make fetch exit 1 with nothing on stdout.
Requires: executable=python3; scope=test

from unittest import mock
from cli.testing import cli_runner

with mock.patch("fxrates_app.fetch.download_archive", return_value=b"this is not a zip"):
    code, out, err = cli_runner("fetch")
assert code == 1
assert out == ""
=== END AC fetch-bad-archive ===

=== AC fetch-missing-member ===
Intent: A valid zip that lacks eurofxref-hist.csv makes fetch exit 1, and nothing is stored from the other member.
Requires: executable=python3; scope=test

import io
import zipfile
from unittest import mock
from cli.testing import cli_runner
from persistence.testing import db_session

date = "2999-06-05"
zbuf = io.BytesIO()
with zipfile.ZipFile(zbuf, "w") as z:
    z.writestr("other.csv", f"Date,ZZH,\n{date},1.5,\n")

with mock.patch("fxrates_app.fetch.download_archive", return_value=zbuf.getvalue()):
    code, out, err = cli_runner("fetch")
assert code == 1
assert out == ""

with db_session() as db:
    assert db.rates.list_by_date(date=date) == []
=== END AC fetch-missing-member ===

=== AC fetch-invalid-csv-rejected ===
Intent: An archive whose CSV has an invalid rate is a rejected file: exit 3, nothing on stdout, and the valid first row is not stored.
Requires: executable=python3; scope=test

import csv
import io
import zipfile
from unittest import mock
from cli.testing import cli_runner
from persistence.testing import db_session

good_date = "2999-06-12"
bad_date = "2999-06-11"
buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow(["Date", "ZZH", ""])
w.writerow([good_date, "1.5", ""])
w.writerow([bad_date, "1.0x", ""])
zbuf = io.BytesIO()
with zipfile.ZipFile(zbuf, "w") as z:
    z.writestr("eurofxref-hist.csv", buf.getvalue())

with mock.patch("fxrates_app.fetch.download_archive", return_value=zbuf.getvalue()):
    code, out, err = cli_runner("fetch")
assert code == 3
assert out == ""

with db_session() as db:
    assert db.rates.list_by_date(date=good_date) == []
    assert db.rates.list_by_date(date=bad_date) == []
=== END AC fetch-invalid-csv-rejected ===

## User Acceptance

- None.

## Guardrails

- Every failure test stubs the download; none opens a network connection.
- A failed fetch writes nothing to stdout and leaves all stored rates unchanged.
