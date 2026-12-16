#!/bin/bash
# Replay the proved reductions. This does not claim global optimality.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python -B -c "import sys, flint, numpy; print(sys.version, 'python-flint', flint.__version__, 'numpy', numpy.__version__); assert __debug__"
bash candidate/check.sh
bash anchored/check.sh
bash faces/check.sh
bash structure/replay.sh
bash structure/replay_delaunay.sh
python -B geometry.py
bash maps/replay.sh compact
echo 'PASS. Verified N23 reductions, local result and the two graph 744 tests. No global exclusion census is claimed.'
