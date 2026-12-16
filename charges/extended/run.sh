#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export LAM=5 H=9 BS=2.7 ITER=1.05 TS=.005 GS=.05
mkdir -p records
pids=()
for j in 0 1 2;do
    python3 campaign.py "$1" "$j" 3 6 "$2$j" &
    pids+=("$!")
done
for p in "${pids[@]}";do wait "$p";done
