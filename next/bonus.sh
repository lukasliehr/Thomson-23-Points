#!/bin/bash
set -euo pipefail
export LC_ALL=C
printf '%s\n' "$@" | xargs -P "${CORES:-2}" -n1 bash -euo pipefail -c '
 f=$1
 ./bgroup results/$f.r results/$f.b 44 strong.gt > results/$f.blog
 tail -1 results/$f.blog
 ./bdivide results/$f.b results/$f.c 21 strong.gt > results/$f.clog
 tail -1 results/$f.clog
' _
