#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
bash build.sh
python3 -B check.py r1.json r2.json r3.json
