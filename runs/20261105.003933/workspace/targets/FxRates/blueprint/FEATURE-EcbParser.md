---
drydock_blueprint_id: 430ad8e0-88ca-404b-9610-869ab62101c9
drydock_core_id: 430ad8e0-88ca-404b-9610-869ab62101c9
---
# FEATURE: ECB Parser

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Parse and fully validate an ECB history CSV before any write. |
| Depends On | ARCHITECTURE.md |
| Provides | ecb.parse_history |

## Purpose

Turn the text of an ECB history file into the rate entries to store, or reject the whole file. The
parser is a pure function with no database access.

## Interface

- Module `ecb` exports `parse_history(text: str)` and `RejectedFile`, an `Exception` subclass.
- `parse_history` returns an object with two attributes:
  - `entries`: a list of `(date, currency, rate)` tuples, one for every non-`N/A` value. The rate is
    the published text, kept verbatim, so `0.943` never becomes `0.9430`.
  - `dates`: the number of dates with at least one stored rate.
- A valid header with no data rows returns no entries and zero dates.

## Rules

1. The file is CSV, read with the `csv` module. The header's first field is `Date` and every other
   field is a three-letter uppercase currency code. The empty last field that the ECB's trailing
   comma produces is ignored.
2. Each row is a date (`YYYY-MM-DD`, a real calendar date, not repeated within the file) followed by
   one value per currency.
3. The value `N/A` means no rate, and no entry is produced for it. Any other value must match
   `[0-9]+(\.[0-9]+)?` and be nonzero.
4. The whole text is checked before anything is returned. A row with the wrong field count, an
   invalid or repeated date, or an invalid value raises `RejectedFile`, as does an invalid header.

## Programmatic Acceptance

=== AC parse-valid-verbatim ===
Intent: Every non-N/A value becomes an entry with its published text kept verbatim, N/A produces no entry, and dates counts only dates with at least one rate. The expected entries are derived from the same rows that build the input.
Requires: executable=python3; scope=test

import csv
import io

from ecb import parse_history

currencies = ["USD", "JPY", "HRK"]
rows = [
    ["2025-01-30", "1.0403", "160.30", "N/A"],
    ["2025-01-29", "0.943", "161.5", "N/A"],
    ["2025-01-28", "N/A", "N/A", "N/A"],
]

buffer = io.StringIO()
writer = csv.writer(buffer, lineterminator="\n")
writer.writerow(["Date"] + currencies + [""])
for row in rows:
    writer.writerow(row + [""])
text = buffer.getvalue()

expected = {
    (row[0], currency, value)
    for row in rows
    for currency, value in zip(currencies, row[1:])
    if value != "N/A"
}
expected_dates = len({row[0] for row in rows if any(v != "N/A" for v in row[1:])})

result = parse_history(text)
entries = list(result.entries)
assert len(entries) == len(expected)
assert set(entries) == expected
assert result.dates == expected_dates
=== END AC parse-valid-verbatim ===

=== AC parse-header-only ===
Intent: A valid header with no data rows is a valid file that yields no entries and zero dates.
Requires: executable=python3; scope=test

import csv
import io

from ecb import parse_history

buffer = io.StringIO()
writer = csv.writer(buffer, lineterminator="\n")
writer.writerow(["Date", "USD", "JPY", ""])
text = buffer.getvalue()

result = parse_history(text)
assert len(list(result.entries)) == 0
assert result.dates == 0
=== END AC parse-header-only ===

=== AC parse-rejects-invalid ===
Intent: Each rule violation rejects the whole file with RejectedFile: invalid header, wrong field count, malformed or impossible date, repeated date, and values that are not nonzero decimals. A valid first row never rescues a file with a bad later row.
Requires: executable=python3; scope=test

import csv
import io

from ecb import RejectedFile, parse_history

assert issubclass(RejectedFile, Exception)

def build(header, rows):
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        writer.writerow(row)
    return buffer.getvalue()

good_header = ["Date", "USD", "JPY", ""]
good_row = ["2025-02-04", "1.0345", "160.12", ""]

cases = {
    "wrong first header field": (["Day", "USD", "JPY", ""], [good_row]),
    "lowercase currency": (["Date", "usd", "JPY", ""], [good_row]),
    "four letter currency": (["Date", "USDX", "JPY", ""], [good_row]),
    "too few fields": (good_header, [good_row, ["2025-02-03", "1.0274", ""]]),
    "too many fields": (good_header, [good_row, ["2025-02-03", "1.0274", "159.01", "", "9.9"]]),
    "unpadded date": (good_header, [good_row, ["2025-2-03", "1.0274", "159.01", ""]]),
    "impossible date": (good_header, [good_row, ["2025-02-30", "1.0274", "159.01", ""]]),
    "month thirteen": (good_header, [good_row, ["2025-13-01", "1.0274", "159.01", ""]]),
    "repeated date": (good_header, [good_row, ["2025-02-04", "1.0274", "159.01", ""]]),
    "letter in value": (good_header, [good_row, ["2025-02-03", "1.0x", "159.01", ""]]),
    "zero value": (good_header, [good_row, ["2025-02-03", "0", "159.01", ""]]),
    "zero with decimals": (good_header, [good_row, ["2025-02-03", "0.000", "159.01", ""]]),
    "negative value": (good_header, [good_row, ["2025-02-03", "-1.5", "159.01", ""]]),
    "leading dot": (good_header, [good_row, ["2025-02-03", ".5", "159.01", ""]]),
    "trailing dot": (good_header, [good_row, ["2025-02-03", "1.", "159.01", ""]]),
    "empty value": (good_header, [good_row, ["2025-02-03", "", "159.01", ""]]),
}

for name, (header, rows) in cases.items():
    text = build(header, rows)
    try:
        parse_history(text)
    except RejectedFile:
        continue
    raise AssertionError(f"not rejected: {name}")
=== END AC parse-rejects-invalid ===

=== AC parse-supplied-files ===
Intent: The supplied January file parses to exactly the non-N/A cells of its own rows, with 22 dates and 176 rates per INSTRUCTIONS.md, and the supplied bad file is rejected as a whole.
Requires: executable=python3; scope=test

import csv
import io

from ecb import RejectedFile, parse_history

with open("sources/eurofxref-hist_2025-01.csv", encoding="utf-8", newline="") as handle:
    text = handle.read()

rows = list(csv.reader(io.StringIO(text)))
header = rows[0]
expected = set()
dates = set()
for row in rows[1:]:
    for index in range(1, len(header)):
        if header[index] and row[index] != "N/A":
            expected.add((row[0], header[index], row[index]))
            dates.add(row[0])

result = parse_history(text)
entries = list(result.entries)
assert len(entries) == len(expected)
assert set(entries) == expected
assert result.dates == len(dates)
assert len(dates) == 22
assert len(entries) == 176
assert all(currency != "HRK" for _, currency, _ in entries)

with open("sources/eurofxref-hist_bad.csv", encoding="utf-8", newline="") as handle:
    bad_text = handle.read()

try:
    parse_history(bad_text)
except RejectedFile:
    pass
else:
    raise AssertionError("bad file was not rejected")
=== END AC parse-supplied-files ===

## User Acceptance

- None.

## Guardrails

- The parser never accesses the database.
- The parser never converts a rate to a float or normalizes its text.
- The parser validates the entire text before returning anything.
