#!/bin/bash
set -euo pipefail
export LC_ALL=C
mkdir -p results
printf '%s\n' "$@" | xargs -P "${CORES:-4}" -n1 bash -euo pipefail -c '
 f=$1
 ./group results/$f.r results/$f.s 44 sharp.gt >results/$f.slog
 tail -1 results/$f.slog
 if [[ -s results/$f.s ]] && [[ "$f" != *23 ]]; then
    ./group results/$f.s results/$f.t 65 charge.gt >results/$f.tlog
    tail -1 results/$f.tlog
 fi
' _
