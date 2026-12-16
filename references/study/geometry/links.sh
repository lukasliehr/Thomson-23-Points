#!/bin/bash
set -euo pipefail
export PATH="$HOME/N16/env/py/bin:$PATH"
gcc -O3 -march=native -DLINK_CENSUS -DMAXN=20 -DPLUGIN="$PWD/poly.c" ../census/plantri58/plantri.c -o poly_links
jobs=()
for i in {0..5}; do
  ./poly_links -pc3m4f4 -e43:48 -u 18 "$i/6" > "link-$i.txt" 2> "link-$i.log" &
  jobs+=($!)
done
for p in "${jobs[@]}"; do wait "$p"; done
for i in {0..5}; do
  awk -v k="$i" '$1=="g6"&&$2==k {print $4}' link-*.txt > "18-cut$i.g6"
done
wc -l 18-cut*.g6
grep -h '^[0-9]' link-*.txt
cat link-*.log
