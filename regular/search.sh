#!/bin/bash
# Optional numerical proposal example. Work in a fresh directory, preserving old witnesses.
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
export src=${N23_BASE:-$(dirname "$here")}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
scratch=$(mktemp -d "$here/proposal.XXXXXXXX")
echo "Proposal directory $scratch"
cd "$scratch"
cp "$here"/{search,mesh,opp,cov,verify,propose}.py .
cp "$here"/{oracle,opposite,cov,verify}.cpp "$here"/iv.hpp "$here"/compile.sh .
python3 "$src"/angles/build.py
for unit in oracle opposite cov; do
    out=$unit
    if [[ $unit == cov ]]; then out=covfit; fi
    g++ -Ofast -march=native -ffast-math -shared -std=c++20 -fPIC "$unit.cpp" -o "$out.so"
done
bash compile.sh
python3 -u search.py 8 145 147
python3 -u - <<'PY'
from opp import *
run(Mesh(147),np.load('s147.npy'),7,'o147.npy',sc=(.12,.15,.035,.23,.05))
PY
POLISH=7 python3 -u propose.py 145
P=o POLISH=7 python3 -u propose.py 147
python3 -u verify.py certs/*.xz
