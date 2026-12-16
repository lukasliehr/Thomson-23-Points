#!/bin/bash
set -euo pipefail
f=${1:-hard23}
./pathcolor results/$f.s results/$f.low 43 low.pt >results/$f.low.log
./pathcolor results/$f.low results/$f.hi 49 high.pt >results/$f.hi.log
./pathcolor results/$f.hi results/$f.deg 50 deg.pt >results/$f.deg.log
wc -l results/$f.{s,low,hi,deg}
