#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
here="$(dirname "$(realpath "$0")")"
export N23_BASE="$(realpath "${N23_BASE:-$here/..}")"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
cp "$N23_BASE"/crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$d/"
cd "$d"
bash build.sh
ln -s vector.so cuts.so
python3 -B "$here/compare_readers.py"
