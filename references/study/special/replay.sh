#!/usr/bin/env bash
# Exact verification and header reconstruction, one process at a time.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
work=$(mktemp -d ./replay.XXXXXX)
trap 'rm -rf -- "$work"' EXIT
g++ -O3 -std=c++20 ../counts/ref/bern.cpp -o "$work/bern"
mkdir "$work/certs"
for d in 3 4 5 6 11 12 13 14 15
do
  cert="certs/prop$d.json"
  cp "$cert" "$work/certs/"
  python -B verify_hist.py "$work/bern" "$cert" | tee "$work/certs/cert$d.log"
  cmp "certs/cert$d.log" "$work/certs/cert$d.log"
done
cp make_header.py "$work/"
(cd "$work" && python -B make_header.py 3 4 5 6 11 12 13 14 15)
cmp hist18.h "$work/hist18.h"
sha256sum hist18.h
python -B verify_hist.py "$work/bern" certs/n18_m47_n4_6.json
