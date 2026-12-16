#!/usr/bin/env bash
# No numerical optimizer or stage3 search logs needed.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$(dirname "$0")"
: "${JOBS:=3}"
tmp=$(mktemp -d "$PWD/check.XXXXXXXX")
trap 'for a in "$tmp"/job?.g6 "$tmp"/job?.bin "$tmp"/job?.log "$tmp"/verify; do if test -f "$a";then unlink "$a";fi;done; rmdir "$tmp"' EXIT
"${CXX:-g++}" -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno verify.cpp -o "$tmp/verify"
python3 selection.py
python3 unpack.py "$tmp" "$JOBS"
pids=()
for ((i=0;i<JOBS;i++)); do
    "$tmp/verify" "$tmp/job$i.g6" "$tmp/job$i.bin" >"$tmp/job$i.log" &
    pids+=("$!")
done
for p in "${pids[@]}";do wait "$p";done
for ((i=0;i<JOBS;i++)); do tail -1 "$tmp/job$i.log"; done
echo 'PASS all extended records'
