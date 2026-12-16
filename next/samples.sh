#!/bin/bash
set -euo pipefail
mkdir -p inputs
for n in 19 20 21 22 23; do
 case "$n" in
  19) mod=1003 ;;
  20) mod=4027 ;;
  21) mod=19003 ;;
  22) mod=70109 ;;
  23) mod=300007 ;;
 esac
 for j in 17 157 281 351 592 755 811 950; do
    ../census/cores -m4c4g "$n" "$((j*mod/997))/$mod" sample-tmp > /dev/null
    cat sample-tmp
 done > inputs/test$n.g6
done
wc -l inputs/test*.g6
