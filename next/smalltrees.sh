#!/bin/bash
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
ulimit -c 0
mkdir -p sparse
cat results/hard23.p results/fifth23.deg > sparse/original
split -d -n l/16 sparse/original sparse/part
printf "%02d\n" {0..15} | xargs -P "${CORES:-4}" -n1 bash -euo pipefail -c '
 f="sparse/part$1"
 ./tree "$f" "$f.open" 31 low.pt 1 2000000000 v > "$f.log"
 test "$(tail -1 "$f.log"|cut -d" " -f2)" -eq "$(wc -l < "$f")"
 tail -1 "$f.log"' _
cat sparse/part??.open > sparse/remaining.g6
sha256sum sparse/original sparse/remaining.g6
wc -l sparse/original sparse/remaining.g6
