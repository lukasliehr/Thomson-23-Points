#!/usr/bin/env bash
# The project root contains maps, faces, experiments and references.
set -euo pipefail
cd "$(dirname "$0")"
export src="${N23_BASE:-$(cd .. && pwd)}"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export CHECKER="$tmp/verify.so"
"${CXX:-g++}" -std=c++20 -O3 -shared -fPIC "$src/experiments/verify23.cpp" -o "$CHECKER"
python3 header.py --check
"${CXX:-g++}" -std=c++20 -O2 check_header.cpp -o "$tmp/check_header"
"$tmp/check_header" | python3 check_header.py
python3 replay_angles.py "${JOBS:-4}" peak.json low.json high.json anon.json deg.json
for family in small min5; do
    python3 exact.py "$family" "$family-final.xz" peak.json low.json high.json
done
