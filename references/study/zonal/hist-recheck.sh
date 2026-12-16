#!/usr/bin/env bash
# Exact replay only. The original histogram input and witness streams remain on Worldstream.
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
export INPUTDIR="${INPUTDIR:-$root/../census}"
export INPUTDIR="$(cd "$INPUTDIR" && pwd)"
export PROJECT_POINTS="${PROJECT_POINTS:-$root/../N18/points.txt}"
workers="${1:-5}"
export PYTHON="${PYTHON:-$HOME/N16/env/py/bin/python}"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1
(
    cd "$INPUTDIR"
    sha256sum -c 18-hist.sha256
    sha256sum -c 18-extra-hist.sha256
)
dest="$(mktemp -d "$root/recheck.XXXXXX")"
echo "Checking in $dest"
cp "$root"/*.py "$root"/{hist,histcut,histdeep,histlast,tri-transfer}.log "$dest"
cd "$dest"
ln -s "$root"/{hist,full,min18} .
ln -s "$root"/lib18_{5,6}_{stable,fast}.so .
"$PYTHON" -c "from replay import upper; print(upper(18))"
nice -n 8 "$PYTHON" histreplay.py "$workers" | tee hist-replay.log
LIMIT=31 nice -n 8 "$PYTHON" histcut.py 1 replay | tee histcut-replay.log
LIMIT=511 nice -n 8 "$PYTHON" histcut.py 1 replay | tee histdeep-replay.log
LIMIT=4095 LAST=1 nice -n 8 "$PYTHON" histcut.py 1 replay | tee histlast-replay.log
"$PYTHON" status.py histcut histdeep histlast
"$PYTHON" histledger.py last | tee hist-last.log
LIMIT=65000 nice -n 8 "$PYTHON" reuse.py last "$workers" | tee reuse.log
LIMIT=8191 nice -n 8 "$PYTHON" refine.py "$workers" replay | tee refine-replay.log
"$PYTHON" nearby.py n18-refined.csv | tee matches-final.log
"$PYTHON" final.py | tee final.log
cmp "$root/n18-queue.csv" n18-queue.csv
