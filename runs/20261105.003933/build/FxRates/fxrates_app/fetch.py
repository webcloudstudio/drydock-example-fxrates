"""Download and unpack the ECB history archive.

``download_archive`` is the only code in the application that touches the network. The ``fetch``
command calls it through the module attribute (``fetch.download_archive()``) so tests can replace
it. Extraction is pure: it reads the archive from memory and never writes a file.
"""

from __future__ import annotations

import io
import zipfile
from urllib.request import urlopen

__all__ = ["ARCHIVE_MEMBER", "ARCHIVE_URL", "TIMEOUT_SECONDS", "ArchiveError", "download_archive", "extract_csv_text"]

ARCHIVE_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"
ARCHIVE_MEMBER = "eurofxref-hist.csv"
TIMEOUT_SECONDS = 60


class ArchiveError(Exception):
    """The downloaded bytes are not a zip archive holding the history CSV as UTF-8 text."""


def download_archive() -> bytes:
    """Return the raw bytes of the ECB history zip. Network failures raise ``OSError``."""
    with urlopen(ARCHIVE_URL, timeout=TIMEOUT_SECONDS) as response:
        return response.read()


def extract_csv_text(archive: bytes) -> str:
    """Return the text of ``eurofxref-hist.csv`` read from the zip bytes in memory."""
    try:
        with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
            payload = bundle.read(ARCHIVE_MEMBER)
    except zipfile.BadZipFile as exc:
        raise ArchiveError("downloaded data is not a zip archive") from exc
    except KeyError as exc:
        raise ArchiveError(f"archive has no {ARCHIVE_MEMBER}") from exc
    try:
        return payload.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ArchiveError(f"{ARCHIVE_MEMBER} is not UTF-8 text ({exc.reason})") from exc
