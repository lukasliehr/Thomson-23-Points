#!/bin/bash
set -euo pipefail
export N23_BASE="${N23_BASE:-$(cd .. && pwd)}"
sed -e 's/\.06\*eps,\.0000002,\.000020/.006*eps,.00000002,.000002/g' -e 's/verify(g,\.12)/verify(g,.01)/g' stream.cpp >tight.cpp
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$N23_BASE/link" -shared -fPIC -DSHARED tight.cpp -o tight.so
python3 -B tight.py "$@"
