#!/bin/bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
export N23_BASE="${N23_BASE:-$(cd "$here/.." && pwd)}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
cp "$here"/{build.sh,make_verifier.py,orthant.hpp,replay.py,test.py} .
bash build.sh
python3 test.py "$here"
