#!/usr/bin/env bash
set -euo pipefail
export PATH="$HOME/N16/env/py/bin:$PATH"
gcc -O3 -march=native -DMAXN=20 -DPLUGIN=../sample.c -o sample plantri58/plantri.c
pids=()
for s in 0 1 2 3; do
  ./sample -pc4 -f4 -u -e42: 18 "$s/4" > "sample18-$s.out" 2>"sample18-$s.log" &
    pids+=("$!")
done
./sample -pc4 -f4 -u -e39: 17 >sample17.out 2>sample17.log
python -B sample.py 17 sample17.out
for pid in "${pids[@]}"; do wait "$pid"; done
python -B sample.py 18 sample18-*.out
