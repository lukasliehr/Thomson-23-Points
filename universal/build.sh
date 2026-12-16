#!/bin/bash
set -euo pipefail
g++ -std=c++20 -O3 -march=native -ffp-contract=off -frounding-math -fno-fast-math -I../regular face.cpp -o face
