#!/bin/bash
# Optional scalar cross-check of selected narrow-margin exterior comparisons.
set -euo pipefail
unset PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
here="$(dirname "$(realpath "$0")")"
export N23_BASE="$(realpath "${N23_BASE:-$here/..}")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp "$N23_BASE"/crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$work/"
cd "$work"
bash build.sh
ln -s vector.so cuts.so
sed -e 's/dep>72/dep>90/' -e 's/limit=800000/limit=5000000/' -e 's/\.06\*eps,\.0000002,\.000020/.015*eps,.00000012,.000005/g' -e 's/verify(g,\.12)/verify(g,.02)/g' "$N23_BASE/link/verify.cpp" >tighter.cpp
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$N23_BASE/link" -shared -fPIC -DSHARED tighter.cpp -o tighter.so
python3 -B "$here/direct.py"
