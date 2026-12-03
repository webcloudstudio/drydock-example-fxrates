---
drydock_blueprint_id: 2c667d6c-44e4-4efa-8238-a8936f89a6f8
drydock_core_id: 2c667d6c-44e4-4efa-8238-a8936f89a6f8
---
# FEATURE: Load Visibility

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | A load that completes while the server runs is visible to the next HTTP request. |
| Depends On | FEATURE-ServeCommand.md, FEATURE-LoadCommand.md, FEATURE-Stats.md |
| Consumes | fxrates load, GET /stats, fxrates serve |

## Purpose

The service reads the store afresh on each request, so rates loaded with `fxrates load` while `fxrates serve` is running appear without a restart.

## Behavior

- Request handling holds no cache of rows, counts, or connections between requests.
- Each request opens its own view of the store through the persistence library, so a committed load is seen by the next request.
- Re-loading the same file leaves what the API reports unchanged.

## Database Interface

- None — persistence is owned by DATABASE.md.

## Programmatic Acceptance

=== AC visibility-load-then-stats ===
Intent: Stats read before a load and after it differ by exactly the dates and rates in the loaded file, and loading the same file again changes nothing.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

import csv
import os
import tempfile
from cli.testing import cli_runner
from app_server.testing import web_client

codes = ["ZZX", "ZZY"]
rows = [
    ("2998-05-02", ["1.25", "2.5"]),
    ("2998-05-01", ["1.5", "N/A"]),
]
stored = sum(1 for _, values in rows for v in values if v != "N/A")

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "visibility.csv")
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["Date"] + codes + [""])
        for d, values in rows:
            writer.writerow([d] + values + [""])

    client = web_client()
    response = client.get("/stats")
    assert response.status_code == 200
    before = response.json()

    code, out, err = cli_runner("load", path)
    assert code == 0
    parsed = list(csv.reader(out.splitlines()))
    assert parsed[0] == ["dates", "rates"]
    assert parsed[1] == [str(len(rows)), str(stored)]

    response = client.get("/stats")
    assert response.status_code == 200
    after = response.json()
    assert after["dates"] == before["dates"] + len(rows)
    assert after["rates"] == before["rates"] + stored
    assert after["last"] >= max(d for d, _ in rows)

    code, out, err = cli_runner("load", path)
    assert code == 0

    response = client.get("/stats")
    assert response.status_code == 200
    assert response.json() == after
=== END AC visibility-load-then-stats ===

=== AC visibility-load-then-currencies ===
Intent: A currency introduced by a load shows up in the very next GET /currencies, and was absent before the load.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

import csv
import os
import tempfile
from cli.testing import cli_runner
from app_server.testing import web_client

currency = "ZZQ"
date = "2998-04-01"
rate = "3.125"

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "one.csv")
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["Date", currency, ""])
        writer.writerow([date, rate, ""])

    client = web_client()
    response = client.get("/currencies")
    assert response.status_code == 200
    assert currency not in response.json()["currencies"]

    code, out, err = cli_runner("load", path)
    assert code == 0

    response = client.get("/currencies")
    assert response.status_code == 200
    assert currency in response.json()["currencies"]
=== END AC visibility-load-then-currencies ===

## User Acceptance

- None.

## Guardrails

- No module-level or process-level cache of rows or counts may sit between a request and the store.
- A rejected load changes nothing that the API reports.
