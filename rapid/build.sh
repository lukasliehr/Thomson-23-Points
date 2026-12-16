#!/bin/bash
set -euo pipefail
src="${N23_BASE:-..}"
mkdir -p logs
sed -e 's/struct Verifier {/#include "octets.hpp"\nstruct Verifier {/' -e 's/^       Face f;/       Eight::Octets f;/' "$src/link/verify.cpp" >stream.cpp
grep -q 'Eight::Octets f;' stream.cpp
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$src/link" -shared -fPIC -DSHARED stream.cpp -o cuts.so
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$src/link" -shared -fPIC -DSHARED "$src/link/verify.cpp" -o scalar.so
