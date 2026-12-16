#!/bin/bash
# Repeat the N=23 reduction on Worldstream. Nothing in this driver claims the exterior.
set -euo pipefail
cd "$(dirname "$0")"
export N23_BASE="$PWD" src="$PWD" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -s 65536
ulimit -c 0
: "${JOBS:=8}"
: "${CORES:=$JOBS}"
export CORES JOBS
mode=${1:-audit}
case "$mode" in
  full|audit|records|enumerate|lists|endpoint) ;;
  *) echo 'Use audit, full, enumerate, records, endpoint or lists' >&2; exit 2 ;;
esac
if [[ "$mode" == full || "$mode" == records ]]; then
    JOBS=3 bash next/prerequisites.sh
    bash chamber/check.sh
    python3 -B charges/pressure.py charges/first.json
fi
if [[ "$mode" != lists && "$mode" != endpoint ]]; then
    bash poles/check.sh
    bash universal/replay.sh
fi
if [[ "$mode" == full || "$mode" == enumerate ]]; then
    bash stage3/bulk-replay.sh
fi
if [[ "$mode" == full || "$mode" == records ]]; then
    bash regular/check.sh
    bash rapid/replay.sh
fi
if [[ "$mode" == full || "$mode" == records || "$mode" == endpoint ]]; then
    bash link/replay.sh conditional
    bash terminal/check.sh
    bash crown/validate.sh
    bash paired/replay.sh
    bash toward/trigger.sh
    bash floors/check.sh
    bash beyond/replay.sh
    bash outer/replay.sh
fi
(cd stage3 && python3 -B charts.py)
python3 -B families/coverage.py
python3 -B families/chart.py
python3 -B families/near.py
python3 -B families/hinges.py
python3 -B families/flip.py
python3 -B families/ties.py
python3 -B families/strata.py
python3 -B families/quotient.py
python3 -B families/filter.py
python3 -B continuation/refinement.py --lists
python3 -B continuation/topology.py
python3 -B continuation/last.py --lists
echo "PASS $mode. Graph 600 only. The weak-edge exterior remains open."
