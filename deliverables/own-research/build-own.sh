#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd -- "$(dirname -- "$0")/../.." && pwd)"
python3 -B "$ROOT_DIR/scripts/project.py" --target paper1 "$@"
python3 -B "$ROOT_DIR/scripts/project.py" --target thesis "$@"
