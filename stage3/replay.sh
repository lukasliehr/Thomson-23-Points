#!/bin/bash
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
: "${JOBS:=8}"
scratch=$(mktemp -d "$PWD/check.XXXXXXXX")
echo "Replay scratch $scratch"
args=(-std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno)
g++ "${args[@]}" test.cpp -o "$scratch/test"; "$scratch/test"
g++ "${args[@]}" verify.cpp -o "$scratch/normal"
g++ "${args[@]}" -DOPPOSITE verify.cpp -o "$scratch/coupled"
for mode in "${@:-base}"; do python3 -B unpack.py "$scratch" "$JOBS" "$mode"; done
cd "$scratch"
printf "%s\n" *.g6 | xargs -P "$JOBS" -n1 bash -euo pipefail -c '
 p=${1%.g6}
 cmd=normal; if [[ $p == opp.* ]]; then cmd=coupled; fi
 ./"$cmd" "$1" "$p.bin" > "$p.log"
 n=$(wc -l <"$1")
 grep -q "^PASS $n " "$p.log"
 echo "$p $(tail -1 "$p.log")"' _
awk '/^PASS/{n+=$2;cpu+=$NF;f+=$7;q+=$9;if(m==0||$5<m)m=$5}END{print "certificates",n,"min",m,"faces",f,"pairs",q,"CPU",cpu}' *.log
