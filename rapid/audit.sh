#!/bin/bash
set -euo pipefail
src="${N23_BASE:-..}"
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$src/link" audit.cpp -o audit
./audit
