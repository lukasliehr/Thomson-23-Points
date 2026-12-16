#!/bin/bash
# Assemble completed trees added after the initial archive in the Worldstream discovery folder.
set -euo pipefail
cd "$(dirname "$0")"
file=$1
shift
files=(saved18/replay.log)
for i in 3997 692 2170 564 4061 "$@"; do
    f=logs/finish$i
    test -e "trees/$i.xz"
    grep -q "^proved $i " "$f"
    files+=("$f")
done
python -B summary.py "${files[@]}" >replay.new
mv replay.new replay.log
cd ../families
cp "$file" disk.json
for a in coverage chart near hinges flip strata quotient ties; do
    python -B "$a.py" --write >"logs/$a"
    tail -n 3 "logs/$a"
done
python -B filter.py >logs/filter
cat logs/filter
