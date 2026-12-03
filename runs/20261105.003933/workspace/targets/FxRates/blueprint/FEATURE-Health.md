---
drydock_blueprint_id: 345fe6ee-298d-4c78-9c24-10907bd26263
drydock_core_id: 345fe6ee-298d-4c78-9c24-10907bd26263
---
# FEATURE: Health

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Answer the liveness check GET /health without touching the database. |
| Depends On | FEATURE-WebServer.md |
| Provides | GET /health |
| Consumes | app_server.create_app |

## Purpose

`GET /health` tells a caller that the service is up. The harness polls it to learn when `fxrates serve` is ready.

## Behavior

- `GET /health` returns status 200 with the JSON body `{"status": "ok"}`.
- The handler never opens the database. It answers even when the selected store is missing.

## Database Interface

- None — persistence is owned by DATABASE.md.

## Programmatic Acceptance

=== AC health-ok ===
Intent: GET /health answers 200 with a JSON body whose status is ok, read back as parsed JSON.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
response = client.get("/health")
assert response.status_code == 200
body = response.json()
assert body == {"status": "ok"}
=== END AC health-ok ===

=== AC health-no-database ===
Intent: Health does not open the store, so it answers 200 even when DATABASE_URL names a database that does not exist.
Requires: executable=python3; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from drydock_acceptance import database_environment
from app_server.testing import web_client

with database_environment(url="missing/app.db") as root:
    client = web_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert not (root / "missing").exists()
=== END AC health-no-database ===

## User Acceptance

- None.

## Guardrails

- The health handler must not read or write the database.
- The health response body contains only the `status` key.
