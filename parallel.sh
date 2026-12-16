#!/bin/bash
# Timed replay of the graph and candidate reductions in isolated copies.
set -euo pipefail
unset PYTHONOPTIMIZE
cd "$(dirname "$0")"
root=$PWD
out=$(mktemp -d "$root/../full.XXXXXXXX")
echo "Replay directory $out"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1
ulimit -s 65536
ulimit -c 0
: "${SCAN:=26}"
: "${TREES:=14}"
: "${FINAL:=5}"
: "${EXTERIOR:=9}"
: "${FACES:=4}"
: "${INPUTS:=3}"
export SCAN TREES FINAL EXTERIOR FACES INPUTS
date -Ins |tee "$out/start"
echo "workers $SCAN $TREES $FINAL $EXTERIOR $FACES $INPUTS" |tee "$out/resources"
timed_reduction_stage(){
    local stage=$1
    shift
    cd "$out/$stage"
    export N23_BASE=$PWD src=$PWD
    local status=0
    { time "$@" >"$out/$stage.log" 2>&1; } 2>"$out/$stage.time" || status=$?
    printf '%d\n' "$status" >"$out/$stage.status"
    echo "Stage $stage ended with status $status at $(date -Ins)"
    return "$status"
}
check_reduction_inputs(){
    JOBS="$INPUTS" bash next/prerequisites.sh && bash chamber/check.sh
}
check_shared_prices(){
    local n
    n=$(python3 -B -c 'import json;print(len(json.load(open("charges/first.json"))["floors"]))')
    test "$n" -gt 0
    seq 0 "$((n-1))" | xargs -P "$FACES" -n 1 python3 -B charges/pressure.py charges/first.json
}
ids=()
for a in bulk compact endpoint exterior inputs shared regular;do
   mkdir "$out/$a"
   cp -a --reflink=auto "$root/." "$out/$a/"
done
timed_reduction_stage bulk env CORES="$SCAN" bash stage3/bulk-replay.sh & ids+=("$!")
timed_reduction_stage compact env JOBS="$TREES" bash rapid/replay.sh & ids+=("$!")
timed_reduction_stage endpoint env JOBS="$FINAL" bash reduction.sh endpoint & ids+=("$!")
timed_reduction_stage exterior env JOBS="$EXTERIOR" bash descent/complete.sh & ids+=("$!")
timed_reduction_stage inputs check_reduction_inputs & ids+=("$!")
timed_reduction_stage shared check_shared_prices & ids+=("$!")
timed_reduction_stage regular bash regular/check.sh & ids+=("$!")
failure=0
for j in "${ids[@]}";do wait "$j" || failure=1;done
test "$failure" -eq 0
mkdir "$out/audit"
cp -a --reflink=auto "$root/." "$out/audit/"
timed_reduction_stage audit bash reduction.sh audit
date -Ins |tee "$out/end"
echo 'PASS all N=23 verification stages'
