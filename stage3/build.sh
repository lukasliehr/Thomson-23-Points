#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
src=${N23_BASE:-..}
g++ -std=c++20 -O3 -march=native -ffast-math -shared -fPIC -I"$src/next" fit.cpp -o fit.so
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno verify.cpp -o verify
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -shared -fPIC -DSHARED verify.cpp -o vplain.so
