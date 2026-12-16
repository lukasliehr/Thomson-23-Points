#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
here="$(cd "$(dirname "$0")" && pwd)"
export N23_BASE="$(realpath "${N23_BASE:-$here/..}")"
d=$(mktemp -d "$here/check.XXXXXXXX")
echo "Replay scratch $d"
cp "$N23_BASE"/crown/{metric.cpp,metric.hpp,metric8.inc,build.sh} "$d/"
cd "$d"
bash build.sh
ln -s vector.so cuts.so
if (( $# )); then
  python3 -B "$here/verify.py" "$@"
else
  python3 -B "$here/verify.py" "$here"/records/trigger38-*.xz
fi
