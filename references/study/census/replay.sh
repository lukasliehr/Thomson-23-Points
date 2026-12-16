#!/usr/bin/env bash
# Execute from census/ in an empty scratch copy of the source files.
# No software installation is needed beyond curl, tar, gcc and Python 3.
set -euo pipefail
export PATH="$HOME/N16/env/py/bin:$PATH"
bash plantri_setup.sh
gcc -O3 -march=native -DMAXN=20 -DPLUGIN=../census.c -o census plantri58/plantri.c
pids=()
for s in 0 1 2 3; do
    ./census -pc4 -u 18 "$s/4" > "18-$s.csv" 2> "18-$s.log" &
    pids+=("$!")
done
for n in 15 16 17; do
    ./census -pc4 -u "$n" > "$n.csv" 2>"$n.log"
done
for pid in "${pids[@]}"; do wait "$pid"; done
python -B summarize.py | tee counts.txt
bash pairs.sh
bash no44.sh
python -B profile.py | tee profile.txt
