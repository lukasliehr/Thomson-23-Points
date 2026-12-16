#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export N23_BASE="$(cd .. && pwd)"
mkdir -p roots trees mtree
opts=(-std=c++20 -O3 -march=native -mprefer-vector-width=512 -ffast-math -shared -fPIC)
g++ "${opts[@]}" src/fast.cpp -o j.so
g++ "${opts[@]}" src/learn.cpp -o learnfit.so
scratch=$(mktemp -d "$PWD/check.XXXXXXXX")
cp ../crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$scratch/"
(cd "$scratch" && bash build.sh)
cp "$scratch"/{metric.so,vector.so} .
ln -snf vector.so cuts.so
