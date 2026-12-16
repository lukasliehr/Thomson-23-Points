#!/bin/bash
# Replay the candidate graph after the terminal and hull theorems.
set -euo pipefail
unset PYTHONOPTIMIZE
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
python3 -B "$N23_BASE/floors/check.py" "$N23_BASE/floors/floors.xz"
python3 -B "$here/descend.py" --125
python3 -B "$N23_BASE/beyond/bridge.py" march
python3 -B "$N23_BASE/beyond/first.py" 125 150 38
python3 -B "$N23_BASE/outer/verify.py" prefix tails case37
echo "PASS all candidate exterior comparisons"
