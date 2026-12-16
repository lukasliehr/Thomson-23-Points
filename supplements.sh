#!/bin/bash
# Optional checks. The main check.sh has no dependency on these comparisons.
set -euo pipefail
unset PYTHONOPTIMIZE
cd "$(dirname "$0")"
export N23_BASE="$PWD" JOBS="${JOBS:-6}" PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -s 65536
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$tmp/"
(
  cd "$tmp"
  bash build.sh
  ln -s vector.so cuts.so
  python3 -B "$N23_BASE/beyond/bridge.py" mid
  python3 -B "$N23_BASE/stem37/verify.py" "$N23_BASE/stem37/records/trigger37-125-150-m125.xz"
  python3 -B "$N23_BASE/stem38/verify.py" "$N23_BASE/stem38/records/trigger38-150-180.xz"
  for a in orbit37 nonedges;do
    python3 -B "$N23_BASE/productbounds/check.py" "$N23_BASE/productbounds/$a.xz"
  done
)
bash orthant/check.sh
echo 'PASS supplementary checks'
