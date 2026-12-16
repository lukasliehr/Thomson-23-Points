#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
export N23_BASE="$(realpath "${N23_BASE:-..}")"
d=$(mktemp -d "$PWD/check.XXXXXXXX")
echo "Replay scratch $d"
mkdir "$d/work"
ln -s "$N23_BASE/stage3" "$d/stage3"
ln -s "$PWD/certs" "$d/work/conditional"
cd "$d/work"
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -fPIC -shared -DSHARED "$N23_BASE/link/verify.cpp" -o cuts.so
JOBS="${LINK_JOBS:-${JOBS:-3}}" python3 -B "$N23_BASE/link/cap_trees.py" | tee results.csv
python3 -B ../../join.py results.csv
python3 -B ../../upper.py ../../upper.xz
python3 -B ../../inner.py ../../inner.xz remaining.json
diff -u ../../remaining.json remaining.json
cat remaining.json
