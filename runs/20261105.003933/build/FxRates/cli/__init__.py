"""fxrates command line. ``main`` parses, dispatches, and returns an exit code; it never exits.

Exit codes: 0 success, 1 operational failure, 2 usage error, 3 rejected file.
Diagnostics go to standard error only.
"""

from __future__ import annotations

import sys

from cli import commands
from cli.errors import EXIT_OPERATIONAL, EXIT_USAGE, OperationalError, UsageError
from cli import parser

__all__ = ["main"]

# Application commands are registered when the CLI is imported, so ``main`` and the
# ``cli_runner`` helper both see them. Importing this module twice is harmless.
from fxrates_app.commands import register_commands  # noqa: E402

register_commands()


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else list(argv)
    try:
        namespace = parser.parse(args)
        return commands.dispatch(namespace)
    except UsageError as exc:
        # The parser has already written the usage line to stderr; add the reason.
        print(f"fxrates: error: {exc}", file=sys.stderr)
        return EXIT_USAGE
    except SystemExit as exc:
        # argparse exits for --help (status 0). Return its status instead of exiting.
        return exc.code if isinstance(exc.code, int) else EXIT_USAGE
    except OperationalError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_OPERATIONAL
