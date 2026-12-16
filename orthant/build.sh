#!/bin/bash
set -euo pipefail
python3 make_verifier.py
opts=(-std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$N23_BASE/link" -I"$N23_BASE/rapid" -shared -fPIC -DSHARED)
g++ "${opts[@]}" orth_scalar.cpp -o orth_scalar.so
g++ "${opts[@]}" orth_vector.cpp -o orth_vector.so
