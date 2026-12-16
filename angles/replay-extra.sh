#!/usr/bin/env bash
# Supplemental witnesses require the stronger nonedge caps, see distances/strong.sh.
set -euo pipefail
cd "$(dirname "$0")"
export src="${N23_BASE:-$(cd .. && pwd)}"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export CHECKER="$tmp/verify.so"
"${CXX:-g++}" -std=c++20 -O3 -shared -fPIC "$src/experiments/verify23.cpp" -o "$CHECKER"
for family in small min5; do
    python3 supplement.py "$family"
done
python3 path_extra.py
python3 remaining.py > "$tmp/remaining.csv"
cmp remaining.csv "$tmp/remaining.csv"
python3 overlap.py
