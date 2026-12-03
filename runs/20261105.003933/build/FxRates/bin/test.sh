#!/bin/sh
# CommandCenter Operation
# Name: Run Test Suite
# Type: batch

# Runs `pytest -q` from the application root inside the project's .venv.
# Exits non-zero on any failure. Output is captured to data/logs/ and echoed.

set -eu

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
PROJECT_DIR=$(cd "$SCRIPT_DIR/.." && pwd)
LOG_DIR="$PROJECT_DIR/data/logs"
TIMESTAMP=$(date '+%Y-%m-%d_%H%M%S')
LOG_FILE="$LOG_DIR/test_$TIMESTAMP.log"

mkdir -p "$LOG_DIR"
cd "$PROJECT_DIR"

if [ ! -f ".venv/bin/activate" ]; then
    echo "error: .venv not found; create it with 'uv venv' and 'uv sync'" >&2
    exit 1
fi

# shellcheck disable=SC1091
set +u
. ".venv/bin/activate"
set -u

echo "=== test started at $(date '+%Y-%m-%d %H:%M:%S') ===" > "$LOG_FILE"
echo "Working dir: $PROJECT_DIR" >> "$LOG_FILE"
echo "---" >> "$LOG_FILE"

status=0
python -m pytest -q >> "$LOG_FILE" 2>&1 || status=$?

cat "$LOG_FILE"
echo "=== test finished at $(date '+%Y-%m-%d %H:%M:%S') with exit $status ===" | tee -a "$LOG_FILE"
exit "$status"
