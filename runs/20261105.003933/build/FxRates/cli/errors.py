"""Exit-code convention and the error types the dispatcher translates into exit codes."""

from __future__ import annotations

EXIT_OK = 0
EXIT_OPERATIONAL = 1
EXIT_USAGE = 2
EXIT_REJECTED_FILE = 3


class OperationalError(Exception):
    """An expected failure of a command; main reports it on stderr and returns EXIT_OPERATIONAL."""


class UsageError(Exception):
    """A malformed command line; main returns EXIT_USAGE. The message is written to stderr first."""
