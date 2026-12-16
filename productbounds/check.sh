#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
here="$(dirname "$(realpath "$0")")"
export N23_BASE="$(realpath "${N23_BASE:-$here/..}")"
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
cp "$N23_BASE"/crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$work/"
cd "$work"
bash build.sh
ln -s vector.so cuts.so
for a in orbit37 nonedges;do
    python3 -B "$here/check.py" "$here/$a.xz"
done
