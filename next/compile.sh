#!/bin/bash
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
type=${1:-core}
cd "$(dirname "$0")"
: "${N23_BASE:=$(cd .. && pwd)}"
export N23_BASE
mkdir -p inputs results logs
python3 -B pin.py
python3 -B build_tables.py
python3 -B enhanced.py
python3 -B bonus.py
tar xzf "$N23_BASE/references/study/census/plantri58.tar.gz" plantri58/plantri.c
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  plantri58/plantri.c" | sha256sum -c
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN=bands.c -DBMAX=100 -o fullcores plantri58/plantri.c
args=(-std=c++20 -O3 -march=native -mprefer-vector-width=512 -Wall)
g++ "${args[@]}" -fno-math-errno -ffp-contract=fast screen.cpp -o screen
g++ "${args[@]}" -fno-math-errno -ffp-contract=fast audit.cpp -o audit
parts=(refine bgroup bdivide)
if [[ "$type" = full ]]; then
 python3 -B path_tables.py
 python3 -B palette.py
 python3 -B mkpalette.py
 python3 -B pathgen.py
 python3 -B splitgen.py
 python3 -B sitetree.py
 parts+=(group pathcolor tree bsingle sitetree)
fi
for helper in "${parts[@]}"; do
 g++ "${args[@]}" -ffast-math "$helper.cpp" -o "$helper"
done
