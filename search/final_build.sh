#!/bin/bash
# Optional numerical proposal tools. No program here is required by check.sh.
set -euo pipefail
cd "$(dirname "$0")"
export N23_BASE="$(cd .. && pwd)"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
bash build.sh
lib="$(dirname "$(dirname "$(command -v python3)")")/lib"
flags=(-std=c++20 -O3 -march=native -mprefer-vector-width=512 -ffast-math -fopenmp-simd -shared -fPIC)
g++ "${flags[@]}" src/scanner.cpp -o libscanner.so
python3 -B final_seeds.py
for orbit in 37 38;do
   (
     cd "../stem$orbit"
     mkdir -p mtree
     for f in j.so cuts.so vector.so metric.so learnfit.so;do ln -sfn "../search/$f" "$f";done
     link=(-I../search -I../search/src -Wl,-rpath,"$lib" -L"$lib" -llapack -lblas)
     g++ "${flags[@]}" affine.cpp "${link[@]}" -o affine.so
     if [[ "$orbit" == 37 ]];then
        g++ "${flags[@]}" scanner.cpp -o scannerlib.so
        g++ "${flags[@]}" fast.cpp "${link[@]}" -o fast.so
     else
        ln -sfn ../search/libscanner.so libscanner.so
        g++ "${flags[@]}" schur.cpp "${link[@]}" -o libschur.so
     fi
   )
done
