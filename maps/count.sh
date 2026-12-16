#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
# Set PLANTRI to the source file from the study tarball.
pt=${PLANTRI:-../references/study/census/plantri58/plantri.c}
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  $pt" | sha256sum -c
gcc -O3 -march=native -DMAXN=25 -o plantri "$pt"
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN=degrees.c -Dexmax=2 -Dmaxval=8 -o trimaps "$pt"
./plantri -m5g 23 min5.g6
./plantri -pm5g 23 poly5.g6
./trimaps -m4g 23 subset.g6 > counts23-v2.csv
cmp counts23.csv counts23-v2.csv
python -B census.py
tail -n 4 audit.log | sha256sum -c
