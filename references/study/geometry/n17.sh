#!/bin/bash
set -euo pipefail
export PATH="$HOME/N16/env/py/bin:$PATH"
gcc -O3 -march=native -DMAXN=20 -DPLUGIN="$PWD/n17.c" ../census/plantri58/plantri.c -o p17
pids=()
for i in 0 1; do
  ./p17 -pc3m4f5 -e39:45 -u 17 "$i/2" > "pent-$i.txt" 2> "pent-$i.log" &
  pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
cat pent-*.log
