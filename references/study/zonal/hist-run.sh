#!/usr/bin/env bash
# Run in zonal/ after the sibling census produces both sets of graph6 files.
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
export INPUTDIR="${INPUTDIR:-$root/../census}"
export INPUTDIR="$(cd "$INPUTDIR" && pwd)"
workers="${1:-13}"
export PYTHON="${PYTHON:-python3}"
export PROJECT_POINTS="${PROJECT_POINTS:-$root/../N18/points.txt}"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1
(
    cd "$INPUTDIR"
    sha256sum -c 18-hist.sha256
    sha256sum -c 18-extra-hist.sha256
)
dest="$(mktemp -d "$root/hist-run.XXXXXX")"
echo "Writing $dest"
cp "$root"/*.py "$root"/fast16.cpp "$root"/minimum16.cpp "$root"/histstage.sh "$dest"
cp "$root"/tri-transfer.log "$dest"
cp -r "$root"/min18 "$dest"
cd "$dest"
"$PYTHON" -c "from replay import upper; print(upper(18))"
"$PYTHON" prepare.py 18 5 fast
"$PYTHON" prepare.py 18 6 fast
"$PYTHON" prepare.py 18 6
"$PYTHON" prepare.py 18 6 quick
nice -n 8 "$PYTHON" histsweep.py "$workers" | tee hist.log
nice -n 8 "$PYTHON" histreplay.py "$workers" | tee hist-replay.log
"$PYTHON" status.py
LIMIT=31 nice -n 8 "$PYTHON" histcut.py "$workers" run | tee histcut.log
LIMIT=31 nice -n 8 "$PYTHON" histcut.py 1 replay | tee histcut-replay.log
"$PYTHON" status.py histcut
"$PYTHON" histledger.py remaining | tee hist-remaining.log
bash histstage.sh "$workers" deep
bash histstage.sh "$workers" last 4095
LIMIT=65000 nice -n 8 "$PYTHON" reuse.py last "$workers" --search | tee reuse.log
"$PYTHON" nearby.py n18-open.csv | tee matches.log
LIMIT=8191 SEARCH_LIB=quick nice -n 8 "$PYTHON" refine.py "$workers" run | tee refine.log
LIMIT=8191 nice -n 8 "$PYTHON" refine.py "$workers" replay | tee refine-replay.log
"$PYTHON" nearby.py n18-refined.csv | tee matches-final.log
"$PYTHON" final.py | tee final.log
