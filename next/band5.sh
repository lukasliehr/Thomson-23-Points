#!/bin/bash
set -euo pipefail
export LC_ALL=C
pt="${PT:-../census/plantri58/plantri.c}"
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  $pt" | sha256sum -c
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN=bands.c -DBMAX=5 -DBMIN=5 "$pt" -o bands5
mkdir -p intervals
{
 for n in 22 23; do
   if [[ $n == 22 ]]; then m=2; else m=8; fi
   for ((i=0;i<m;i++)); do echo "$n" "$i" "$m"; done
 done
} | xargs -P "${CORES:-4}" -n3 bash -euo pipefail -c '
 base=intervals/k$1.$2
 ./bands5 -m4c4g "$1" "$2/$3" "$base.g6" 2>"$base.generate"
 ./screen "$base.g6" "$base.left" >"$base.log"
 ./refine "$base.left" "$base.r" 35 >"$base.rlog"
 if [[ "$1" == 22 ]]; then
    ./bgroup "$base.r" "$base.b" 44 strong.gt >"$base.blog"
    ./bdivide "$base.b" "$base.c" 21 strong.gt >"$base.clog"
 else
    ./group "$base.r" "$base.s" 44 sharp.gt >"$base.slog"
 fi
 echo "$base done"
' _
for n in 22 23; do
 cat intervals/k$n.*.g6 >inputs/fifth$n.g6
 cat intervals/k$n.*.left >results/fifth$n.left
 cat intervals/k$n.*.r >results/fifth$n.r
 if [[ $n == 22 ]]; then cat intervals/k$n.*.c >results/fifth$n.c; else cat intervals/k$n.*.s > results/fifth$n.s; fi
done
[[ `wc -l < inputs/fifth22.g6` -eq 162528 && `wc -l < inputs/fifth23.g6` -eq 371850 ]]
wc -l inputs/fifth*.g6 results/fifth*
