#!/bin/bash
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
ulimit -c 0
mkdir -p sparse6
split -d -n l/8 results/sixth23.g6 sparse6/part
printf "%02d\n" {0..7} | xargs -P "${CORES:-4}" -n1 bash -euo pipefail -c '
 f="sparse6/part$1"
 ./tree "$f" "$f.open" 31 low.pt 1 2000000000 v > "$f.log"
 test "$(tail -1 "$f.log"|cut -d" " -f2)" -eq "$(wc -l < "$f")"
 tail -1 "$f.log"' _
cat sparse6/part??.open > sparse6/remaining6.g6
sha256sum results/sixth23.g6 sparse6/remaining6.g6
wc -l results/sixth23.g6 sparse6/remaining6.g6
