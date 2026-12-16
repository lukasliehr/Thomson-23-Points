#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
g++ -O3 -march=native -ffp-contract=off -fno-fast-math -frounding-math -fPIC -shared -std=c++20 verify.cpp -o directed.new.so
mv directed.new.so directed.so
