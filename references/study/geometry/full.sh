#!/bin/bash
set -euo pipefail
export PATH="$HOME/N16/env/py/bin:$PATH"
gcc -O3 -march=native -DMAXN=20 -DPLUGIN="$PWD/poly.c" ../census/plantri58/plantri.c -o poly
jobs=()
./poly -pc3m4f4 -e46:48 -u 18 > extra.txt 2> extra.log &
jobs+=($!)
./poly -pc3m4f4 -e39:45 -u 17 > full17.txt 2> full17.log &
jobs+=($!)
for i in {0..5}; do
  ./poly -pc3m4f4 -e42:48 -u 18 "$i/6" > "full-$i.txt" 2> "full-$i.log" &
  jobs+=($!)
done
for p in "${jobs[@]}"; do wait "$p"; done
for i in 0 1 2; do
  awk -v k="$i" '$1=="g6"&&$2==k {print $4}' extra.txt | LC_ALL=C sort -u > "18-extra$i.g6"
done
for n in 17 18; do
  VERIFY3=1 python -B totals.py "$n" > "totals$n.csv" 2> "hashes$n.txt"
done
