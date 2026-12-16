#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export N23_BASE="${N23_BASE:-$(cd .. && pwd)}"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
if test "${1:-}" != --lists;then (cd "$N23_BASE/rapid" && bash build.sh);fi
python3 -B refinement.py "$@"
python3 -B topology.py
if test "${1:-}" = --lists;then python3 -B last.py --lists;else python3 -B last.py;fi
