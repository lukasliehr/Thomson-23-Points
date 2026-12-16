#!/bin/bash
set -euo pipefail
export LC_ALL=C
printf '%s\n' "$@" | xargs -P "${CORES:-2}" -n1 bash -euo pipefail -c '
 f=$1
 ./divide results/$f.s results/$f.d 22 strong.gt > results/$f.dlog
 tail -1 results/$f.dlog
 if [[ -s results/$f.d ]]; then
    ./divide results/$f.d results/$f.e 48 push.gt >results/$f.elog
    tail -1 results/$f.elog
 fi
' _
