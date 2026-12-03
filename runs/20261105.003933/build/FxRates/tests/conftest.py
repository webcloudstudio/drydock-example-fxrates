"""Shared pytest fixtures for the fxrates test suite.

Tests never open a network connection. Database locations are isolated per test by
clearing the inherited environment and restoring it afterwards.
"""

from __future__ import annotations

import ipaddress
import socket
from collections.abc import Callable, Iterator
from typing import Any

import pytest

from fxrates_app.config import DATABASE_PATH_ENV, DATABASE_URL_ENV


def _is_local_address(address: Any) -> bool:
    """Return True for Unix socket paths and for connections to a loopback host."""
    if not isinstance(address, tuple) or not address:
        return True  # AF_UNIX connections name a filesystem path, not a network host
    host = address[0]
    if not isinstance(host, str):
        return False
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


@pytest.fixture(autouse=True)
def deny_non_loopback_sockets(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Refuse every socket connection to a non-loopback address for every test.

    The suite must pass with network access denied, so any attempt to connect to a
    remote host raises ``OSError`` instead of reaching the network.
    """
    real_connect = socket.socket.connect
    real_connect_ex = socket.socket.connect_ex

    def guarded_connect(self: socket.socket, address: Any) -> None:
        if not _is_local_address(address):
            raise OSError(f"network connection denied in tests: {address!r}")
        real_connect(self, address)

    def guarded_connect_ex(self: socket.socket, address: Any) -> int:
        if not _is_local_address(address):
            raise OSError(f"network connection denied in tests: {address!r}")
        return real_connect_ex(self, address)

    monkeypatch.setattr(socket.socket, "connect", guarded_connect)
    monkeypatch.setattr(socket.socket, "connect_ex", guarded_connect_ex)
    yield


@pytest.fixture
def database_env(monkeypatch: pytest.MonkeyPatch) -> Iterator[Callable[..., None]]:
    """Clear the database variables for this test, then let the test set them.

    Call the returned setter with ``url=`` and/or ``path=`` to define a variable;
    omit a keyword to leave that variable unset.
    """
    monkeypatch.delenv(DATABASE_URL_ENV, raising=False)
    monkeypatch.delenv(DATABASE_PATH_ENV, raising=False)

    def set_env(*, url: str | None = None, path: str | None = None) -> None:
        if url is not None:
            monkeypatch.setenv(DATABASE_URL_ENV, url)
        if path is not None:
            monkeypatch.setenv(DATABASE_PATH_ENV, path)

    yield set_env
