#!/bin/bash
set -euo pipefail
export LC_ALL=C
pt="${PT:-../census/plantri58/plantri.c}"
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  $pt" | sha256sum -c
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN=bands.c -DBMAX=6 -DBMIN=6 "$pt" -o bands6exact
mkdir -p sixth
{
 for n in 22 23; do
   if [[ $n == 22 ]]; then m=6; else m=24; fi
   for ((i=0;i<m;i++)); do echo "$n" "$i" "$m"; done
 done
} | xargs -P "${CORES:-4}" -n3 bash -euo pipefail -c '
 p=sixth/k$1.$2
 ./bands6exact -m4c4g "$1" "$2/$3" 2>"$p.generate" | ./screen - "$p.left" >"$p.log"
 [[ "$(tail -1 "$p.log"|cut -d" " -f2)" = "$(tail -1 "$p.generate"|cut -d" " -f1)" ]]
 ./refine "$p.left" "$p.r" 35 >"$p.rlog"
 if [[ "$1" == 22 ]]; then
    ./bgroup "$p.r" "$p.b" 44 strong.gt >"$p.blog"
    ./bdivide "$p.b" "$p.tail" 21 strong.gt >"$p.clog"
 else
    ./group "$p.r" "$p.s" 44 sharp.gt >"$p.slog"
    ./pathcolor "$p.s" "$p.low" 43 low.pt >"$p.low.log"
    ./pathcolor "$p.low" "$p.tail" 49 high.pt >"$p.hi.log"
 fi
 echo "$p done"
' _
for n in 22 23; do
 cat sixth/k$n.*.tail > results/sixth$n.g6
 awk '/^total/{a+=$2;b+=$4;}END{print a,b}' sixth/k$n.*.log
done
wc -l results/sixth*.g6
