"""Command registry. Later stories register their commands here; this story registers none."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

__all__ = ["Handler", "lookup", "names", "register", "unregister", "commands"]

Handler = Callable[[list[str]], int]


@dataclass(frozen=True)
class Command:
    name: str
    handler: Handler
    help: str


_commands: dict[str, Command] = {}


def register(name: str, handler: Handler, help: str) -> None:
    """Register ``handler`` under ``name``. The handler receives the arguments after the name.

    Registering an existing name replaces its handler, so importing a module twice is harmless.
    """
    if not name or name.startswith("-") or any(ch.isspace() for ch in name):
        raise ValueError(f"invalid command name: {name!r}")
    _commands[name] = Command(name=name, handler=handler, help=help)


def unregister(name: str) -> None:
    """Remove a registered command. Missing names are ignored."""
    _commands.pop(name, None)


def lookup(name: str) -> Handler | None:
    command = _commands.get(name)
    return command.handler if command is not None else None


def names() -> tuple[str, ...]:
    return tuple(_commands)


def commands() -> tuple[Command, ...]:
    return tuple(_commands.values())
