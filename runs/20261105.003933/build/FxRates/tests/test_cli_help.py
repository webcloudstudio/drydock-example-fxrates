"""Help text for the top-level executable and every application command, run in-process.

Help is answered before any database, network, or file access: the store is pointed at a
missing directory and the download function is replaced by a recorder that must stay uncalled.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

import fxrates_app.fetch as ecb_fetch
from cli import registry
from cli.testing import cli_runner

COMMANDS = ("init", "load", "fetch", "serve")


def test_top_level_help_exits_zero_with_text_on_stdout() -> None:
    code, out, err = cli_runner("--help")

    assert code == 0
    assert out.strip() != ""
    assert err == ""


@pytest.mark.parametrize("command", COMMANDS)
@pytest.mark.parametrize("flag", ["--help", "-h"])
def test_command_help_exits_zero_with_text_on_stdout(command: str, flag: str) -> None:
    code, out, err = cli_runner(command, flag)

    assert code == 0
    assert out.strip() != ""
    assert err == ""


@pytest.mark.parametrize("command", COMMANDS)
def test_command_help_names_the_command(command: str) -> None:
    _, out, _ = cli_runner(command, "--help")

    assert out.startswith(f"usage: fxrates {command}")


@pytest.mark.parametrize("command", COMMANDS)
def test_every_registered_command_has_nonempty_registry_help(command: str) -> None:
    listed = {entry.name: entry for entry in registry.commands()}

    assert command in listed
    assert listed[command].help.strip() != ""


def test_top_level_help_lists_every_command() -> None:
    _, out, _ = cli_runner("--help")

    for command in COMMANDS:
        assert command in out


def test_help_does_not_create_database_or_its_parent_directory(
    database_env: Callable[..., None], tmp_path: Path
) -> None:
    database_env(path=str(tmp_path / "missing" / "app.db"))

    for args in (("--help",), ("init", "--help"), ("load", "--help"), ("fetch", "--help"), ("serve", "--help")):
        code, out, _ = cli_runner(*args)
        assert code == 0, args
        assert out.strip() != "", args

    assert not (tmp_path / "missing").exists()


def test_help_does_not_read_the_configured_store(database_env: Callable[..., None], tmp_path: Path) -> None:
    store = tmp_path / "unreadable.db"
    store.write_bytes(b"this is not a sqlite database")
    database_env(path=str(store))
    before = store.read_bytes()

    for command in COMMANDS:
        assert cli_runner(command, "--help")[0] == 0, command

    assert store.read_bytes() == before


def test_fetch_help_never_calls_the_download(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[tuple[tuple[Any, ...], dict[str, Any]]] = []

    def recorder(*args: Any, **kwargs: Any) -> bytes:
        calls.append((args, kwargs))
        raise RuntimeError("download must not be called for help")

    monkeypatch.setattr(ecb_fetch, "download_archive", recorder)

    for flag in ("--help", "-h"):
        code, out, _ = cli_runner("fetch", flag)
        assert code == 0
        assert out.strip() != ""

    assert calls == []


def test_top_level_fetch_name_is_the_module_the_command_calls() -> None:
    import fetch

    assert fetch is ecb_fetch


def test_recorder_installed_on_top_level_fetch_intercepts_the_fetch_command(
    database_env: Callable[..., None], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import fetch

    database_env(path=str(tmp_path / "intercept.db"))
    calls: list[Any] = []

    def recorder(*args: Any, **kwargs: Any) -> bytes:
        calls.append(args)
        raise RuntimeError("stubbed download")

    monkeypatch.setattr(fetch, "download_archive", recorder)

    code, out, _ = cli_runner("fetch")

    assert code == 1
    assert out == ""
    assert len(calls) == 1


def test_init_help_does_not_create_the_store(database_env: Callable[..., None], tmp_path: Path) -> None:
    target = tmp_path / "init-help.db"
    database_env(path=str(target))

    assert cli_runner("init", "--help")[0] == 0

    assert not target.exists()


def test_load_help_does_not_try_to_open_a_file(database_env: Callable[..., None], tmp_path: Path) -> None:
    database_env(path=str(tmp_path / "load-help.db"))

    code, out, err = cli_runner("load", "--help")

    assert code == 0
    assert "csv" in out
    assert err == ""


def test_help_takes_precedence_over_extra_arguments(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[Any] = []
    monkeypatch.setattr(ecb_fetch, "download_archive", lambda *a, **k: calls.append(a) or b"")

    code, out, _ = cli_runner("fetch", "--help", "extra")

    assert code == 0
    assert out.strip() != ""
    assert calls == []
