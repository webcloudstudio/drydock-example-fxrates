"""Makes ``python -m cli`` work; the ``fxrates`` executable calls it."""

import sys

from cli import main

sys.exit(main(sys.argv[1:]))
