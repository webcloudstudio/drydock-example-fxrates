"""Dispatch a parsed command line to its registered handler."""

from __future__ import annotations

import argparse

from cli import registry
from cli.errors import EXIT_USAGE


def dispatch(args: argparse.Namespace) -> int:
    handler = registry.lookup(args.command)
    if handler is None:
        return EXIT_USAGE
    return handler(list(args.arguments))
