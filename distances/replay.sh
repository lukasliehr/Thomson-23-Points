#!/usr/bin/env bash
# Assumes the independent input lemmas in ../HULL.md.
set -euo pipefail
cd "$(dirname "$0")"
bash strong.sh
bash paths.sh
python3 -B opposite.py
bash mix.sh
