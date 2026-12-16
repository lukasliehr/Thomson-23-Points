#!/bin/bash
# Optional independent numerical regression on the signed angular comparisons.
set -euo pipefail
unset PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
here="$(dirname "$(realpath "$0")")"
export N23_BASE="$(realpath "${N23_BASE:-$here/..}")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp "$N23_BASE"/crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$work/"
cp "$here"/face.cpp "$work/"
cd "$work"
bash build.sh
ln -s vector.so cuts.so
python3 -B "$here/angular.py"
# Capture values of the original intervals before the comparison to its adaptive target.
sed -e '/^namespace Eight {/a static V vcenter,vder[3]; static bool captured=false;' -e '/if(!finite8(val)/i\       vcenter=val;for(int h=0;h<3;h++)vder[h]=der[h];captured=true;' octetCov.hpp > probe.hpp
sed 's/"octetCov.hpp"/"probe.hpp"/' vector.cpp >m_probe.cpp
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$N23_BASE/link" -I"$N23_BASE/rapid" -DSHARED face.cpp -o check
./check
