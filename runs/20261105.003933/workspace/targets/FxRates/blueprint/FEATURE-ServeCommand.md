---
drydock_blueprint_id: f7765d3c-7d23-4975-9944-cba2da94fe6f
drydock_core_id: f7765d3c-7d23-4975-9944-cba2da94fe6f
---
# FEATURE: Serve Command

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Run the HTTP API in the foreground on 127.0.0.1 with uvicorn and stop cleanly on SIGTERM. |
| Depends On | FEATURE-CliEntry.md, FEATURE-WebServer.md, FEATURE-Health.md, FEATURE-Init.md |
| Provides | fxrates serve |
| Consumes | app_server.create_app, GET /health, cli.main, fxrates_app.config.database_dsn |

## Purpose

`fxrates serve [--port <n>]` starts the JSON API. The supplied grader starts it on a free port and waits for `GET /health`.

## Behavior

- Serves `app_server.main:app` with uvicorn on `127.0.0.1:<n>`, default port 8000, in the foreground.
- Prints nothing to standard output.
- SIGTERM stops the server cleanly with exit 0.
- A `--port` value that is not an integer is a usage error and exits 2.
- Before binding, the command checks that the selected store (from `database_dsn()`) exists and has the `rates` table, using read-only access. If the file is missing or the table is absent, it exits 1, writes one diagnostic line to standard error, and creates no database file or directory.
- Ordinary opening never initializes a store.

## Database Interface

- None — persistence is owned by DATABASE.md.

## Programmatic Acceptance

=== AC serve-health-and-sigterm ===
Intent: With an initialized scratch store, serve answers GET /health with 200 and status ok within a fixed deadline, and stops with exit 0 after SIGTERM.
Requires: executable=python3; scope=test

import os
import socket
import subprocess
import sys
import time
import urllib.request
import json
from drydock_acceptance import database_environment

fxrates = os.path.abspath("fxrates")

with database_environment(url="serve.db") as root:
    env = dict(os.environ)
    init = subprocess.run([fxrates, "init"], capture_output=True, text=True, env=env, cwd=str(root))
    print(init.stdout)
    print(init.stderr, file=sys.stderr)
    assert init.returncode == 0

    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()

    proc = subprocess.Popen(
        [fxrates, "serve", "--port", str(port)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, cwd=str(root),
    )
    status = None
    body = None
    try:
        deadline = time.time() + 30
        while time.time() < deadline:
            if proc.poll() is not None:
                break
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=2) as r:
                    status = r.status
                    body = json.loads(r.read())
                break
            except Exception:
                time.sleep(0.5)
    finally:
        if proc.poll() is None:
            proc.terminate()
        try:
            out, err = proc.communicate(timeout=20)
        except subprocess.TimeoutExpired:
            proc.kill()
            out, err = proc.communicate()
            raise
        print(err.decode("utf-8", "replace"), file=sys.stderr)
    assert status == 200
    assert body == {"status": "ok"}
    assert proc.returncode == 0
    assert out == b""
=== END AC serve-health-and-sigterm ===

=== AC serve-missing-store ===
Intent: Serve against a store file that does not exist exits 1, prints nothing on standard output, and creates no database file or directory.
Requires: executable=python3; scope=test

import os
import subprocess
import sys
from drydock_acceptance import database_environment

fxrates = os.path.abspath("fxrates")

with database_environment(url="missing/app.db") as root:
    result = subprocess.run(
        [fxrates, "serve", "--port", "0"],
        capture_output=True, text=True, env=dict(os.environ), cwd=str(root), timeout=60,
    )
    print(result.stdout)
    print(result.stderr, file=sys.stderr)
    assert result.returncode == 1
    assert result.stdout == ""
    assert not (root / "missing").exists()
    assert list(root.iterdir()) == []
=== END AC serve-missing-store ===

=== AC serve-uninitialized-store ===
Intent: Serve against an existing but empty database file with no rates table exits 1 and leaves the file empty.
Requires: executable=python3; scope=test

import os
import subprocess
import sys
from drydock_acceptance import database_environment

fxrates = os.path.abspath("fxrates")

with database_environment(url="empty.db") as root:
    store = root / "empty.db"
    store.write_bytes(b"")
    result = subprocess.run(
        [fxrates, "serve", "--port", "0"],
        capture_output=True, text=True, env=dict(os.environ), cwd=str(root), timeout=60,
    )
    print(result.stdout)
    print(result.stderr, file=sys.stderr)
    assert result.returncode == 1
    assert result.stdout == ""
    assert store.stat().st_size == 0
=== END AC serve-uninitialized-store ===

=== AC serve-port-usage ===
Intent: A --port value that is not an integer is a usage error with exit 2 and nothing on standard output.
Requires: executable=python3; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("serve", "--port", "notaport")
assert code == 2
assert out == ""
=== END AC serve-port-usage ===

## User Acceptance

- None.

## Guardrails

- Serve never creates, initializes, or writes a database.
- Serve binds only to 127.0.0.1.
- Serve writes nothing to standard output.
