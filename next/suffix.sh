#!/bin/bash
set -euo pipefail
export LC_ALL=C
{
 for i in {11..0}; do echo 20 "$i" 12; done
 for i in {23..0}; do echo 21 "$i" 24; done
} | xargs -P "${CORES:-4}" -n3 bash -euo pipefail -c '
 name="chunks/$1-$2-$3"
 if [[ -f "$name.gen" || -f "$name.done" ]]; then exit 0; fi
 tmp="$name.aux"
 ./fullcores -m4c4g "$1" "$2/$3" 2>"$tmp.gen" | ./screen - "$tmp.left" >"$tmp.log"
 got=$(tail -1 "$tmp.log" | cut -d" " -f2)
 left=$(tail -1 "$tmp.log" | cut -d" " -f4)
 reported=$(grep "triangulations written" "$tmp.gen" | cut -d" " -f1)
 [[ "$reported" = "$got" && "$(wc -l < "$tmp.left")" -eq "$left" ]]
 # A competing scan may already have this shard. Do not mix the two.
 if [[ -f "$name.gen" || -f "$name.done" ]]; then exit 0;fi
 mv "$tmp.left" "$name.left"
 mv "$tmp.log" "$name.log"
 mv "$tmp.gen" "$name.gen"
 sha256sum "$name.log" "$name.left" >"$name.done"
 echo "$name" "$(tail -1 "$name.log")"' _
