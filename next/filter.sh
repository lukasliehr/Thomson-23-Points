#!/bin/bash
# Stream and check full orders, or verify the stored last-stage inputs on their own.
set -euo pipefail
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd)
export N23_BASE=$(cd "$here/.." && pwd)
export CORES=${CORES:-4}
mode=${1:-certified}
case "$mode" in
  certified) sizes=(19 20 21); build=core ;;
  one) sizes=(19); build=core ;;
  tail) sizes=(19 20 21); build=core ;;
  remaining) sizes=(22 23); build=full ;;
  *) echo 'Use certified, one, tail, or remaining.' >&2; exit 2 ;;
esac
stage=$(mktemp -d "${WORK_ROOT:-$N23_BASE}/scan.XXXXXXXX")
echo "Verification directory $stage"
cp "$here"/*.{h,c,cpp,py,sh,bin} "$stage/"
cd "$stage"
bash compile.sh "$build"
if [[ $mode != tail ]]; then
 bash sweep.sh "${sizes[@]}"
fi
for n in "${sizes[@]}"; do
 name=all$n
 if [[ $mode = tail ]]; then
   cp "$here/results/$name.r" "results/$name.r"
 else
   python3 -B gather.py "$n" chunks
   # Only individual records or complete lines are ever split.
   parts=$CORES
   split -n "l/$parts" -a 3 -d --additional-suffix=.left "results/$name.left" "results/st$n"
   cat results/st"$n"???.left | cmp - "results/$name.left"
   find results -name "st$n???.left" -size +0 -printf '%f\n' | sort | sed 's/\.left$//' > "jobs$n"
   if [[ -s jobs$n ]]; then
     bash runqueues.sh $(cat "jobs$n")
   fi
   : > "results/$name.r"
   while read -r part; do
      test "$(wc -l < "results/$part.left")" -eq "$(tail -1 "results/$part.rlog" | cut -d" " -f2)"
      test "$(wc -l < "results/$part.r")" -eq "$(tail -1 "results/$part.rlog" | cut -d" " -f6)"
      cat "results/$part.r" >>"results/$name.r"
   done <"jobs$n"
 fi
 python3 -B -c "from pathlib import Path; print('Exact reruns now required',len(Path('results/$name.r').read_bytes().splitlines()))"
 test "$(wc -l < "results/$name.r")" -lt 99999999
 if (( n < 23 )); then
   bash bonus.sh "$name"
   test "$(wc -l < "results/$name.r")" -eq "$(tail -1 "results/$name.blog" | cut -d" " -f2)"
   test "$(wc -l < "results/$name.b")" -eq "$(tail -1 "results/$name.blog" | cut -d" " -f6)"
   test "$(wc -l < "results/$name.b")" -eq "$(tail -1 "results/$name.clog" | cut -d" " -f2)"
   test "$(wc -l < "results/$name.c")" -eq "$(tail -1 "results/$name.clog" | cut -d" " -f6)"
   if (( n <= 21 )); then
       if [[ -s results/$name.c ]]; then echo "Unresolved order $n. See $stage/results/$name.c"; exit 1;fi
       echo "Order $n checked to empty queue."
   else
       ./bsingle "results/$name.c" results/open-sites22 70 strong.gt
       test "$(wc -l < "results/$name.c")" -le 49999999
       ./sitetree results/open-sites22 results/remaining22 151 strong.gt 5000 2000000000 > results/remaining22.log
       test "$(wc -l < results/open-sites22)" -eq "$(tail -1 results/remaining22.log|cut -d" " -f2)"
       test "$(wc -l < results/remaining22)" -eq "$(tail -1 results/remaining22.log|cut -d" " -f6)"
       echo 'One-insertion queue (graph6, face index, bit mask, diagnostic)' 
       wc -l results/remaining22
   fi
 else
   ./group "results/$name.r" "results/$name.s" 44 sharp.gt
   bash paint.sh "$name"
   cp "results/$name.deg" results/remaining23
   echo 'No-insertion queue (graph6)'
   wc -l results/remaining23
 fi
done
if [[ $mode = tail ]]; then echo "Only stored final rounds have been checked."
elif [[ $mode = remaining ]]; then echo "Bulk scan finished. Inspect the remaining queues. No global proof is claimed."
else echo "All generated graphs at orders ${sizes[*]} have exact exclusions."
fi
