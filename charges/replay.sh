#!/usr/bin/env bash
# Exact degree-ten face inequalities, new panel table and the whole residual queue.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$(dirname "$0")"
here=$PWD
export N23_BASE="${N23_BASE:-$(cd .. && pwd)}"
export src="$N23_BASE"
scratch=$(mktemp -d "$here/run.XXXXXXXX")
echo "Replay scratch $scratch"
cp "$here"/{scan.sh,compile.sh,charges.py,first.json,checkqueue.py} "$scratch/"
cd "$scratch"
if [[ ${1:-all} != queue-only ]]; then
    pids=()
    for j in 0 1 2;do
        (for i in $(seq "$j" 3 9);do python3 "$here/pressure.py" first.json "$i" || exit 1;done) >"first$j.log" 2>&1 &
        pids+=("$!")
    done
    for p in "${pids[@]}";do wait "$p";done
    cat first?.log
fi
bash compile.sh
python3 charges.py first.json first.pt
python3 palette.py low
python3 charges.py "$src/angles/low.json" check.pt
cmp low.pt check.pt
bash scan.sh
python3 checkqueue.py open-first.g6
cmp open-first.g6 "$here/open-first.g6"
echo 'PASS exact first queue'
