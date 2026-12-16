#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
: "${JOBS:=6}"
export JOBS
for n in "$@"; do
  test -s "../jet/trees/$n.xz"
  test ! -f "logs/finish$n"
  python3 -B augment.py "$JOBS" "$n" >"logs/augment$n"
  test -s "trees/$n.xz"
  python3 -B check.py trees "$n" >"logs/finish$n"
  tail -n 2 "logs/finish$n"
done
