"""Top-level name for the download module.

``import fetch`` yields the very same module object as ``fxrates_app.fetch``, not a copy. The
``fetch`` command reads ``download_archive`` from that module at call time, so replacing
``fetch.download_archive`` replaces what the command would call.
"""

import sys

from fxrates_app import fetch as _fetch

sys.modules[__name__] = _fetch
