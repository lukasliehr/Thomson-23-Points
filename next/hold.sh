#!/bin/bash
set -euo pipefail
export LC_ALL=C
pt="${PT:-../census/plantri58/plantri.c}"
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  $pt" | sha256sum -c
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN=bands.c -DBMAX=100 -DBMIN=6 "$pt" -o bands6
mkdir -p holdout
python -B - <<'PY' >holdout/tasks
from random import Random
r=Random(625018)
for n in (22,23):
 for i in sorted(r.sample(range(4096),16)):print(n,i,4096)
PY
xargs -P "${CORES:-4}" -n3 bash -euo pipefail -c '
 p=holdout/k$1.$2
 ./bands6 -m4c4g "$1" "$2/$3" 2>"$p.generate" | ./screen - "$p.left" >"$p.log"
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
' _ <holdout/tasks
wc -l holdout/*.tail
