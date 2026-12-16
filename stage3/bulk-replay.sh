#!/bin/bash
# Reconstruct all enumeration programs and generate every graph used in this reduction.
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
export N23_BASE="${N23_BASE:-$(cd .. && pwd)}" src="${N23_BASE:-$(cd .. && pwd)}"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 BLIS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
ulimit -s 65536
tmp=$(mktemp -d "$here/scanner.XXXXXXXX")
echo "Bulk scratch $tmp"
cp "$N23_BASE"/next/*.{h,c,cpp,py,sh,bin} "$tmp/"
cp "$here"/{capped.c,bands.sh} "$tmp/"
cd "$tmp"
bash compile.sh full
python3 -B big_tables.py
python3 -B "$here"/../charges/charges.py "$here"/../charges/first.json first.pt
sha256sum weights.bin new.table sharp.gt paths.gt low.pt high.pt first.pt
if [[ "${1:-}" = build ]]; then exit 0; fi
export CORES="${CORES:-8}"
RESIDUES=64 PLUGIN=bands.c bash bands.sh 0 6
RESIDUES=144 PLUGIN=bands.c bash bands.sh 7 10
RESIDUES=192 PLUGIN=capped.c bash bands.sh 11 14
cd "$here"
N23_LEDGER="$tmp/ledger" python3 -B census.py "$tmp"
python3 -B compare.py "$tmp/ledger"
