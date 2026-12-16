#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python -B angle_check.py fa22t.json
python -B obstruction.py tight.json
if [[ "${1-}" == compact ]]; then exit 0; fi
# Use a directory with the N18 study's fast16.cpp, minimum16.cpp and table.py.
src=${ZONAL_SOURCE:-../references/study/zonal}
python -B build.py "$src"
PYTHONPATH="$src${PYTHONPATH:+:$PYTHONPATH}" python -B certify.py replay gap middle broad n4
