#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cmp graph.json ../references/study/N23/graph.json
cmp reference.txt ../references/study/N23/reference.txt
(
    cd ../references/study
    python -B study/local.py 23
    python -B study/graph.py 23
)
python -B check.py
python -B edges.py
python -B slabs.py
python -B verifycuts.py --tight
python -B verifycuts.py
