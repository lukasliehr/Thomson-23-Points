#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
cd "$(dirname "$0")"
export N23_BASE="$(realpath "${N23_BASE:-..}")"
d=$(mktemp -d "$PWD/check.XXXXXXXX")
echo "Replay scratch $d"
cp "$N23_BASE"/crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$d/"
cd "$d"
bash build.sh
ln -s vector.so cuts.so
python3 -B ../trigger.py ../triggers.xz
python3 -B ../trigger.py ../trigger125.xz

python3 -B ../intact.py
python3 -B ../weak.py ../weak.xz
