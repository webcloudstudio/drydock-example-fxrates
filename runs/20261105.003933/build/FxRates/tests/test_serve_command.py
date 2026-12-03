"""``fxrates serve``: usage, store checks before binding, and the in-process run call.

Store checks are exercised through ``cli_runner`` and per-test ``tmp_path`` stores. The uvicorn
server itself is replaced with a stub, so no socket is opened; the real foreground process and its
SIGTERM exit are covered by the programmatic acceptance criterion.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from unittest import mock

import pytest

from cli import registry
from cli.errors import EXIT_OK, EXIT_OPERATIONAL, EXIT_USAGE
from cli.testing import cli_runner
from fxrates_app import serve
from fxrates_app.config import database_dsn
from persistence import initialize_database


def test_serve_is_registered_as_a_command() -> None:
    assert "serve" in registry.names()


def test_serve_port_that_is_not_an_integer_is_a_usage_error_with_nothing_on_stdout(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "app.db"))

    with mock.patch("fxrates_app.serve.run") as run:
        code, out, _ = cli_runner("serve", "--port", "notaport")

    assert code == EXIT_USAGE
    assert out == ""
    run.assert_not_called()


def test_serve_port_out_of_range_is_a_usage_error(database_env: Callable[..., None], tmp_path: Path) -> None:
    database_env(path=str(tmp_path / "app.db"))

    with mock.patch("fxrates_app.serve.run") as run:
        code, out, _ = cli_runner("serve", "--port", "70000")

    assert code == EXIT_USAGE
    assert out == ""
    run.assert_not_called()


def test_serve_on_a_missing_store_exits_1_and_creates_nothing(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    missing = tmp_path / "missing" / "app.db"
    database_env(path=str(missing))

    with mock.patch("fxrates_app.serve.run") as run:
        code, out, err = cli_runner("serve", "--port", "0")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert err.count("\n") == 1
    assert not missing.parent.exists()
    run.assert_not_called()


def test_serve_on_an_empty_file_exits_1_and_leaves_the_file_empty(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    store = tmp_path / "empty.db"
    store.write_bytes(b"")
    database_env(path=str(store))

    with mock.patch("fxrates_app.serve.run") as run:
        code, out, _ = cli_runner("serve", "--port", "0")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    assert store.stat().st_size == 0
    run.assert_not_called()


def test_serve_on_a_store_with_no_rates_table_exits_1(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    store = tmp_path / "other.db"
    store.write_bytes(b"not a database")
    database_env(path=str(store))

    with mock.patch("fxrates_app.serve.run") as run:
        code, out, _ = cli_runner("serve", "--port", "0")

    assert code == EXIT_OPERATIONAL
    assert out == ""
    run.assert_not_called()


def test_serve_on_an_initialized_store_runs_on_the_default_port_8000(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "app.db"))
    initialize_database(database_dsn()).close()

    with mock.patch("fxrates_app.serve.run") as run:
        code, out, _ = cli_runner("serve")

    assert code == EXIT_OK
    assert out == ""
    run.assert_called_once_with(8000)


def test_serve_passes_the_requested_port_to_the_server(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "app.db"))
    initialize_database(database_dsn()).close()

    with mock.patch("fxrates_app.serve.run") as run:
        code, _, _ = cli_runner("serve", "--port", "9123")

    assert code == EXIT_OK
    run.assert_called_once_with(9123)


def test_check_store_accepts_an_initialized_store(database_env: Callable[..., None], tmp_path: Path) -> None:
    database_env(path=str(tmp_path / "app.db"))
    initialize_database(database_dsn()).close()

    serve.check_store(database_dsn())


def test_check_store_refuses_a_missing_file_without_creating_it(tmp_path: Path) -> None:
    missing = tmp_path / "gone.db"

    with pytest.raises(serve.StoreNotReady):
        serve.check_store(str(missing))

    assert not missing.exists()


def test_check_store_refuses_a_missing_file_given_as_a_sqlite_url(tmp_path: Path) -> None:
    missing = tmp_path / "gone-url.db"

    with pytest.raises(serve.StoreNotReady):
        serve.check_store(f"sqlite://{missing}")

    assert not missing.exists()


def test_run_binds_only_to_loopback_and_uses_the_given_port() -> None:
    with mock.patch.object(serve, "_StopOnSignal") as server_class:
        serve.run(4321)

    config = server_class.call_args.args[0]
    assert config.host == "127.0.0.1"
    assert config.port == 4321
    server_class.return_value.run.assert_called_once_with()
