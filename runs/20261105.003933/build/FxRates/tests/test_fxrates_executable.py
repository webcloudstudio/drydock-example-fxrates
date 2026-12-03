"""Packaging check: the fxrates executable at the application root. The only subprocess test."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def test_executable_exists_and_is_executable() -> None:
    script = ROOT / "fxrates"

    assert script.is_file()
    assert os.access(script, os.X_OK)


@pytest.mark.parametrize("argv", [[], ["zz-unknown-command"]])
def test_executable_exits_two_with_empty_stdout_for_usage_errors(argv: list[str]) -> None:
    result = subprocess.run(
        ["./fxrates", *argv],
        cwd=ROOT,
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
        timeout=60,
    )

    assert result.returncode == 2
    assert result.stdout == ""
