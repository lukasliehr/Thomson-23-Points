#!/bin/bash
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
export N23_BASE="${N23_BASE:-$(cd .. && pwd)}"
d=$(mktemp -d "$PWD/check.XXXXXXXX")
echo "Work directory $d"
bash build.sh
python3 -B check.py all |tee "$d/replay"
python3 -B summary.py "$d/replay" >"$d/check"
python3 -B unfinished.py |tee "$d/partial"
diff <(awk '/^proved /{print $2,$3,$4}' partial.log|sort) <(awk '/^proved /{print $2,$3,$4}' "$d/partial"|sort)
diff <(awk '/^proved /{print $2,$3,$4}' replay.log) <(awk '/^proved /{print $2,$3,$4}' "$d/check")

python3 -B second.py second.xz 566 --check |tee "$d/second"
python3 -B "$N23_BASE/continuation/refinement.py" |tee "$d/continuation"
python3 -B "$N23_BASE/continuation/last.py" |tee "$d/last"
