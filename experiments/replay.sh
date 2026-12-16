#!/bin/bash
# Supplement to the structural proof. Verify the actual stored integer factors.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-g++}" -std=c++20 -shared -fPIC -O3 verify23.cpp -o "$tmp/verify23.so"
export N23_INTEGER_CHECKER="$tmp/verify23.so"
export PYTHONPATH="$PWD/../references/study/zonal:$PWD/../maps"
python -B bulk.py
python -B sharetest.py
python -B checkinsert.py
python -B families.py
