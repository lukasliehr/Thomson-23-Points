#!/usr/bin/env bash
# The original peak.json must also pass ../anglecheck.py.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export src="${N23_BASE:-$(cd ../.. && pwd)}"
( python3 check.py && python3 starcheck.py 7 8 ) &
left=$!
python3 allfaces.py
python3 starcheck.py 4
wait "$left"
