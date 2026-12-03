"""CLI dispatch, the registry, and the exit-code convention, run in-process."""

from __future__ import annotations

from collections.abc import Callable, Iterator

import pytest

from cli import registry
from cli.errors import EXIT_OPERATIONAL, EXIT_REJECTED_FILE, OperationalError
from cli.testing import cli_runner


@pytest.fixture
def probe_command() -> Iterator[Callable[..., None]]:
    """Register a command for one test and remove it afterwards."""
    names: list[str] = []

    def add(name: str, handler: registry.Handler, help: str = "probe") -> None:
        registry.register(name, handler, help)
        names.append(name)

    yield add
    for name in names:
        registry.unregister(name)


def test_no_command_returns_usage_code_with_empty_stdout() -> None:
    code, out, err = cli_runner()

    assert code == 2
    assert out == ""
    assert err != ""


def test_unknown_command_returns_usage_code_with_empty_stdout() -> None:
    code, out, _ = cli_runner("zz-unregistered-command")

    assert code == 2
    assert out == ""


def test_unknown_option_on_registered_command_is_passed_to_handler(probe_command) -> None:
    seen: list[list[str]] = []
    probe_command("zz-test-opts", lambda args: seen.append(list(args)) or 0)

    code, _, _ = cli_runner("zz-test-opts", "--json", "-x")

    assert code == 0
    assert seen == [["--json", "-x"]]


def test_help_flag_returns_zero_and_prints_commands_to_stdout(probe_command) -> None:
    probe_command("zz-test-help", lambda args: 0, "help probe")

    code, out, _ = cli_runner("--help")

    assert code == 0
    assert "zz-test-help" in out


def test_handler_return_value_is_main_return_value(probe_command) -> None:
    probe_command("zz-test-rc", lambda args: EXIT_REJECTED_FILE)

    code, _, _ = cli_runner("zz-test-rc")

    assert code == EXIT_REJECTED_FILE


def test_handler_receives_empty_list_when_no_arguments_follow(probe_command) -> None:
    seen: list[list[str]] = []
    probe_command("zz-test-empty", lambda args: seen.append(list(args)) or 0)

    assert cli_runner("zz-test-empty")[0] == 0
    assert seen == [[]]


def test_operational_error_returns_one_and_writes_stderr_only(probe_command) -> None:
    def fails(args: list[str]) -> int:
        raise OperationalError("store unavailable")

    probe_command("zz-test-operational", fails)

    code, out, err = cli_runner("zz-test-operational")

    assert code == EXIT_OPERATIONAL == 1
    assert out == ""
    assert "store unavailable" in err


def test_help_flag_is_not_swallowed_by_a_registered_command(probe_command) -> None:
    seen: list[list[str]] = []
    probe_command("zz-test-passthrough", lambda args: seen.append(list(args)) or 0)

    cli_runner("zz-test-passthrough", "-h")

    assert seen == [["-h"]]


def test_registering_a_name_twice_replaces_the_handler(probe_command) -> None:
    probe_command("zz-test-replace", lambda args: 0)
    probe_command("zz-test-replace", lambda args: 3)

    assert cli_runner("zz-test-replace")[0] == 3


@pytest.mark.parametrize("name", ["", "-bad", "has space"])
def test_register_refuses_invalid_names(name: str) -> None:
    with pytest.raises(ValueError):
        registry.register(name, lambda args: 0, "bad")


def test_registry_lists_registered_names_only(probe_command) -> None:
    probe_command("zz-test-listed", lambda args: 0)

    assert "zz-test-listed" in registry.names()
    registry.unregister("zz-test-listed")
    assert "zz-test-listed" not in registry.names()
