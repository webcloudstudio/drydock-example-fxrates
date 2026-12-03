"""argparse construction. Builds the parse tree from the registry; holds no behavior."""

from __future__ import annotations

import argparse
import sys
from typing import NoReturn

from cli import registry
from cli.errors import UsageError


class _Parser(argparse.ArgumentParser):
    """Raises UsageError instead of exiting, so main can return the usage exit code."""

    def error(self, message: str) -> NoReturn:
        self.print_usage(sys.stderr)
        raise UsageError(message)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(prog="fxrates", description="ECB euro reference rates service.")
    subcommands = parser.add_subparsers(dest="command", required=True, metavar="command")
    for command in registry.commands():
        sub = subcommands.add_parser(command.name, help=command.help, add_help=False)
        sub.add_argument("arguments", nargs=argparse.REMAINDER)
    return parser


def parse(argv: list[str]) -> argparse.Namespace:
    """Return ``command`` and ``arguments`` for a command line.

    A registered command name takes the raw remainder unchanged, so its own options (including
    ``-h``) reach its handler. Anything else goes through argparse, which handles help, unknown
    commands, and a missing command, and raises UsageError for each.
    """
    if argv and registry.lookup(argv[0]) is not None:
        return argparse.Namespace(command=argv[0], arguments=list(argv[1:]))
    return build_parser().parse_args(argv)
