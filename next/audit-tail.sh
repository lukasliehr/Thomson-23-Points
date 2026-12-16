#!/bin/bash
# These trials complement the standard frontier. They are separate from the
# required proof that the 19- through 21-vertex core lists close.
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd)
original="${N23_BASE:-$(cd "$here/.." && pwd)}/next/results"
test -x ./tree
mkdir -p deeper
./tree "$original/treepilot" deeper/tail 127 low.pt 1 200 v >deeper/first.log
./tree deeper/tail deeper/last 1023 low.pt 1 200 v >deeper/second.log
for j in 0 1 2 3; do
 ./tree "$original/check$j" "deeper/more$j" 8191 low.pt 1 200 v >"deeper/x$j.log"
done
./tree "$original/hold.g6" deeper/hold.out 4095 low.pt 1 200 v >deeper/high.log
tail -n1 deeper/*.log
