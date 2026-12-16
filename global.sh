#!/bin/bash
# Replay the reduction, with a separate quick audit of the recorded lists.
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
  full|audit|witnesses|enumerate|checklists) ;;
  *) echo 'Use audit, full, enumerate, witnesses or checklists' >&2; exit 2 ;;
esac
if [[ "$mode" == full || "$mode" == witnesses ]]; then
    JOBS=3 bash next/prerequisites.sh
    bash chamber/check.sh
    python3 -B chamber/hinge_floor.py
    # The ten degree-ten face inequalities are sufficient. All graph decisions
    # on the old 8746-member queue are superseded by the new graph pass.
    python3 -B charges/pressure.py charges/first.json
fi
if [[ "$mode" != checklists ]]; then
    bash poles/check.sh
    bash universal/replay.sh
fi
if [[ "$mode" == full || "$mode" == enumerate ]]; then
    bash stage3/bulk-replay.sh
fi
if [[ "$mode" == full || "$mode" == witnesses ]]; then
    JOBS=3 bash charges/extended/replay.sh
    bash regular/check.sh
    bash stage3/replay.sh base broad
    bash link/replay.sh
fi
(
  cd stage3
  saved=$(sha256sum remaining/open.g6 remaining/alternatives.g6 remaining/open.csv)
  python3 -B combine.py
  echo "$saved" |sha256sum -c
  python3 -B charts.py
  python3 -B tasks.py
)
printf 'PASS %s. Reduction only. The remaining graph cells and exterior slabs require proof.\n' "$mode"
