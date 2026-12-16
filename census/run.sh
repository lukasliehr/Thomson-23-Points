#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p chunks
bash build.sh
export LC_ALL=C
{
    for i in 19 20 21 22 23; do
        case "$i" in
            19) n=1 ;;
            20) n=2 ;;
            21) n=8 ;;
            22) n=24 ;;
            23) n=96 ;;
        esac
        for ((j=0; j<n; j++)); do echo "$i" "$j" "$n"; done
    done
} | tac | xargs -P "${CORES:-8}" -n3 bash -ec 'name="chunks/$1-$2-$3"; ./cores -m4c4u "$1" "$2/$3" >"$name.txt" 2>"$name.log" && echo "$name finished"' _
python3 -B collect.py
