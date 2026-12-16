#!/bin/bash
set -euo pipefail
mkdir -p results
for tag in test hard; do
 for n in 19 20 21 22 23; do
    key=$tag$n
    ./screen inputs/$key.g6 results/$key.left >results/$key.log
    tail -1 results/$key.log
 done
done
