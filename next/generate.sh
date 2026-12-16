#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p inputs
pt="${PT:-../census/plantri58/plantri.c}"
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  $pt" | sha256sum -c
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN=bands.c -DBMAX=4 "$pt" -o bands
for i in 19 20 21 22 23; do ./bands -m4c4g "$i" inputs/hard"$i".g6 & done
wait
wc -l inputs/hard*.g6
