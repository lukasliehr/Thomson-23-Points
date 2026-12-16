#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
bash compile.sh
WRITE_QUEUE=1 python3 -u verify.py certs/*.xz trees/*.tree.xz
