#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export N23_BASE="${N23_BASE:-$(cd .. && pwd)}"
sed -e 's/dep>72/dep>90/' -e 's/limit=800000/limit=5000000/' -e 's/\.06\*eps,\.0000002,\.000020/.015*eps,.00000012,.000005/g' -e 's/verify(g,\.12)/verify(g,.02)/g' "$N23_BASE/link/verify.cpp" >careful.cpp
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$N23_BASE/link" -shared -fPIC -DSHARED careful.cpp -o careful.so
python3 -B close.py "$@"
