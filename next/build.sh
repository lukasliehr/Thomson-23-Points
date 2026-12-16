#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
g++ -std=c++20 -O3 -march=native -mprefer-vector-width=512 -fno-math-errno -ffp-contract=fast -Wall screen.cpp -o screen
