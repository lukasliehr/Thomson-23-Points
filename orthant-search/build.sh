#!/bin/bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
export N23_BASE="${N23_BASE:-$(cd "$here/.." && pwd)}"
test -f "$N23_BASE/crown/metric.cpp"
cp "$here"/{native.cpp,lift.cpp,fit.py} .
cp "$here"/../orthant/{build.sh,make_verifier.py,orthant.hpp,replay.py} .
bash build.sh
cp "$N23_BASE"/crown/{metric.cpp,metric.hpp,metric8.inc} .
bash "$N23_BASE/crown/build.sh"
ln -s vector.so cuts.so
lib="$(dirname "$(dirname "$(command -v python)")")/lib"
opts=(-std=c++20 -O3 -march=native -mprefer-vector-width=512 -ffast-math -fopenmp-simd -shared -fPIC)
g++ "${opts[@]}" "$N23_BASE/search/src/fast.cpp" -o j.so
g++ "${opts[@]}" "$N23_BASE/search/src/learn.cpp" -o learnfit.so
g++ "${opts[@]}" lift.cpp -o lift.so
g++ "${opts[@]}" native.cpp -Wl,-rpath,"$lib" -L"$lib" -llapack -lblas -o coneopt.so
