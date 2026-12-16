#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -fPIC -shared -DSHARED verify.cpp -o cuts.so
d=$(mktemp -d "$PWD/check.XXXXXXXX")
echo "Replay scratch $d"
if [[ "${1:-all}" != conditional ]]; then
    python3 -B verify.py | tee "$d/log"
    python3 -B summary.py "$d/log" > "$d/replay"
    # Identical keys, digests and leaf counts. Arithmetic decisions are made afresh.
    diff <(awk '/^proved /{print $2,$3,$4}' replay.log) <(awk '/^proved /{print $2,$3,$4}' "$d/replay")
fi
python3 -B caps.py >"$d/caps"
python3 -B cap_trees.py >"$d/trees"
diff <(cut -d, -f1,2,7 caps.csv) <(cut -d, -f1,2,7 "$d/caps")
diff <(cut -d, -f1,2,3,7 conditional.csv) <(cut -d, -f1,2,3,7 "$d/trees")
