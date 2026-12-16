#!/usr/bin/env bash
# Run from the zonal folder on a little-endian Linux host.
# Optional first argument selects the number of workers.
set -euo pipefail
workers="${1:-5}"
here="$(cd "$(dirname "$0")" && pwd)"
py="${PYTHON:-python3}"
dest="$(mktemp -d "$here/rebuild.XXXXXX")"
echo "Writing $dest"
cp "$here"/*.py "$here"/fast16.cpp "$here"/minimum16.cpp "$dest"
cp -r "$here"/min17 "$here"/min18 "$dest"
cd "$dest"
tar -xzf "$here/inputs.tar.gz"
for n in 17 18; do
    for degree in 5 6; do
        "$py" prepare.py "$n" "$degree" fast
        "$py" prepare.py "$n" "$degree"
    done
done
export OUT=full MISSES=0,1,2
for n in 17 18; do
    "$py" census_test.py "$workers" 1000000 "$n,37" | tee "full$n.log"
    "$py" replay.py "$workers" "$n,37" | tee "replay$n.log"
    LIMIT=31 "$py" cut.py "$workers" run "$n,37" | tee "cut$n.log"
    LIMIT=31 "$py" cut.py 1 replay "$n,37" | tee "cut$n-replay.log"
    MISSES=0 LIMIT=4095 "$py" cut.py "$workers" run "$n,37" | tee "deep$n.log"
    MISSES=0 LIMIT=4095 "$py" cut.py 1 replay "$n,37" | tee "deep$n-replay.log"
    OUT=extras MISSES=1,2 "$py" census_test.py "$workers" 1000000 "$n,37" | tee "extras$n.log"
    OUT=extras MISSES=1,2 "$py" replay.py "$workers" "$n,37" | tee "extras$n-replay.log"
    OUT=reservoir MISSES=3,4,5,6 "$py" census_test.py "$workers" 8000 "$n,37" | tee "reservoir$n.log"
    OUT=reservoir MISSES=3,4,5,6 "$py" replay.py "$workers" "$n,37" | tee "replay${n}r.log"
done
"$py" candidate.py | tee candidate.log
"$py" neighbors.py | tee neighbors.log
LIMIT=65000 "$py" heavy.py "$workers" | tee heavy.log
"$py" prepare.py 17 5 quick
if grep -Fq 'P|fIID`KGo``@p?O_MG?r?Bs' full/17-37-d0.after; then
    LIMIT=105000 SEARCH_LIB=quick "$py" strong.py fb5af7a0228032d4 | tee strong17.log
fi
"$py" ledger.py | tee ledger.log
