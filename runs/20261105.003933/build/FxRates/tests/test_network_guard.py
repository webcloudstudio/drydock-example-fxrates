"""The autouse guard denies non-loopback socket connections and allows local ones."""

from __future__ import annotations

import socket
from pathlib import Path

import pytest


def _loopback_is_up() -> bool:
    """Return True when a TCP connection over 127.0.0.1 succeeds (false inside a netns with lo down)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.bind(("127.0.0.1", 0))
            server.listen(1)
            port = server.getsockname()[1]
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
                client.connect(("127.0.0.1", port))
    except OSError:
        return False
    return True


def test_connection_to_remote_address_is_refused() -> None:
    # 203.0.113.0/24 is documentation space; the guard must refuse before any packet is sent.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        with pytest.raises(OSError, match="network connection denied"):
            sock.connect(("203.0.113.1", 80))


def test_connection_to_remote_address_ex_reports_refusal() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        with pytest.raises(OSError, match="network connection denied"):
            sock.connect_ex(("203.0.113.1", 80))


def test_unix_socket_connection_is_allowed(tmp_path: Path) -> None:
    path = str(tmp_path / "guard.sock")
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as server:
        server.bind(path)
        server.listen(1)
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
            client.connect(path)
            accepted, _ = server.accept()
            accepted.close()


@pytest.mark.skipif(not _loopback_is_up(), reason="loopback interface is down in this network namespace")
def test_tcp_connection_to_loopback_is_allowed() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        port = server.getsockname()[1]
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect(("127.0.0.1", port))
            accepted, _ = server.accept()
            accepted.close()
            assert client.getpeername() == ("127.0.0.1", port)
