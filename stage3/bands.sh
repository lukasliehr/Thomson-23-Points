#!/bin/bash
# Run in a folder containing the tools from next/compile.sh full and charges/first.pt.
set -euo pipefail
export LC_ALL=C OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -s 65536
ulimit -c 0
pt="${PT:-plantri58/plantri.c}"
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  $pt" | sha256sum -c
a=${1:-7}
b=${2:-9}
export out="span$a-$b"
mkdir "$out"
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN="${PLUGIN:-bands.c}" -DBMAX="$b" -DBMIN="$a" "$pt" -o "$out/gen"
export n=${RESIDUES:-96}
seq 0 $((n-1)) | xargs -P "${CORES:-8}" -n1 bash -euo pipefail -c '
 p=$out/z$1
 "$out/gen" -m4c4g 23 "$1/$n" 2>"$p.generate" | ./screen - "$p.left" >"$p.log"
 [[ "$(tail -1 "$p.log"|cut -d" " -f2)" = "$(tail -1 "$p.generate"|cut -d" " -f1)" ]]
 ./refine "$p.left" "$p.r" 35 >"$p.rlog"
 ./group "$p.r" "$p.s" 44 sharp.gt >"$p.slog"
 ./pathcolor "$p.s" "$p.low" 43 low.pt >"$p.low.log"
 ./pathcolor "$p.low" "$p.hi" 49 high.pt >"$p.hi.log"
 ./pathcolor "$p.hi" "$p.tail" 92 first.pt >"$p.tail.log"
 if test -s "$p.tail"; then
   ./tree "$p.tail" "$p.last" 31 low.pt 1 2000000000 v >"$p.tree.log"
   test "$(tail -1 "$p.tree.log"|cut -d" " -f2)" -eq "$(wc -l < "$p.tail")"
 else : >"$p.last"; fi
 echo "$p done"
' _
cat "$out"/z*.last > "$out/queue.g6"
awk '/^total/{a+=$2;b+=$4;}END{print a,b}' "$out"/z[0-9]*.log
wc -l "$out"/queue.g6
