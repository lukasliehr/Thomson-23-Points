#!/bin/bash
set -euo pipefail
opts=(-std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno)
g++ "${opts[@]}" verify.cpp -o check
g++ "${opts[@]}" -fPIC -shared -DSHARED verify.cpp -o check.so
g++ -std=c++20 -O3 -march=native -ffast-math -fPIC -shared couple.cpp -o pivot.so
