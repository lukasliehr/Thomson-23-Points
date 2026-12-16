#!/bin/bash
set -euo pipefail
export LC_ALL=C
mkdir -p results logs
printf '%s\n' "$@" | xargs -P "${CORES:-4}" -n1 bash -euo pipefail -c '
 f=$1
 ./refine results/$f.left results/$f.r 35 >results/$f.rlog
 tail -1 results/$f.rlog
' _
