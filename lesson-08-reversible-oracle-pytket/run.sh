#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PYTHON="${PYTHON:-python3}"
PYTHONPATH="$HERE" exec "$PYTHON" "$HERE/lesson_08.py"
