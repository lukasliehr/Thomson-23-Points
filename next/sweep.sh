#!/bin/bash
# Stream the graph generator into the integer proof. A successful row
# either has an exact bound or is written, in full, to the queue.
set -euo pipefail
export LC_ALL=C
mkdir -p chunks
pt=${GENERATOR:-./fullcores}
export pt
printf '%s\n' "$@" | xargs -P "${CORES:-4}" -n1 bash -euo pipefail -c '
 n=$1
 case "$n" in
  19) mod=6 ;;
  20) mod=12 ;;
  21) mod=24 ;;
  22) mod=96 ;;
  23) mod=384 ;;
  *) exit 1 ;;
 esac
 for ((i=0;i<mod;i++)); do echo "$n" "$i" "$mod"; done' _ | xargs -P "${CORES:-4}" -n3 bash -euo pipefail -c '
 name="chunks/$1-$2-$3"
 if [[ -f "$name.done" ]]; then exit 0; fi
 "$pt" -m4c4g "$1" "$2/$3" 2>"$name.gen" | ./screen - "$name.left.tmp" > "$name.log.tmp"
 got=$(tail -1 "$name.log.tmp" | cut -d" " -f2)
 left=$(tail -1 "$name.log.tmp" | cut -d" " -f4)
 reported=$(grep "triangulations written" "$name.gen" | cut -d" " -f1)
 [[ "$reported" = "$got" && "$(wc -l < "$name.left.tmp")" -eq "$left" ]]
 mv "$name.left.tmp" "$name.left"
 mv "$name.log.tmp" "$name.log"
 sha256sum "$name.log" "$name.left" >"$name.done"
 echo "$name" "$(tail -1 "$name.log")"' _
