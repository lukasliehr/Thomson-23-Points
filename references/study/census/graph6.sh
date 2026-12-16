#!/usr/bin/env bash
# Optional graph6 lists used in the screening experiments.
set -euo pipefail
export PATH="$HOME/N16/env/py/bin:$PATH"
bash emit.sh
bash sample.sh
bash extra.sh
sha256sum -c graph6.sha256
g++ -O3 -march=native -std=c++20 -o cut cut.cpp
for n in 17 18; do ./cut < <(cat "$n"-r?.g6) > "cut$n.csv"; done
python -B cut_summary.py 17 18 | tee cut_stats.txt
