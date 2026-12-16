#!/usr/bin/env bash
# Run in a scratch directory with N23_BASE set to the N23 project root.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
: "${N23_BASE:?Set N23_BASE to the project root}"
cp "$N23_BASE"/next/{screen.h,predict.h,solve.h,group.h,palette.h,pathlabels.h,group.cpp,tree.cpp,build_tables.py,big_tables.py,path_tables.py,mkpalette.py,pathgen.py,splitgen.py,palette.py,weights.bin} .
python3 path_tables.py
python3 mkpalette.py
python3 pathgen.py
python3 splitgen.py
g++ -std=c++20 -O3 -march=native -mprefer-vector-width=512 -ffast-math pathcolor.cpp -o pathcolor
g++ -std=c++20 -O3 -march=native -mprefer-vector-width=512 -ffast-math tree.cpp -o tree
