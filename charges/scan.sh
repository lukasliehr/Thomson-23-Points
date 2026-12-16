#!/usr/bin/env bash
# Run after compile.sh and generating first.pt with charges.py.
set -euo pipefail
ulimit -s 65536
: "${N23_BASE:?Set N23_BASE}"
q="$N23_BASE/next/queues/order23-through-six.g6"
test "$(wc -l < "$q")" -eq 8746
split -l 2916 -d "$q" inputs
pids=()
for n in 00 01 02; do
    ./pathcolor "inputs$n" "left$n" 92 first.pt >"pass$n.log" 2>&1 &
    pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat left00 left01 left02 >open-first.g6
cat pass??.log
wc -l open-first.g6
