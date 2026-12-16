#!/usr/bin/env bash
# Stage just four files from the N16 repository, pinned to a single revision.
set -euo pipefail
cd "$(dirname "$0")"
repo=${1:-../../N16_public}
ref=094168ed9815742b62607a49b38f8a9c9fc9f3be
path=Certificates/Reference
if [[ $repo != --staged ]]; then
    for f in reduction/degree/{check.py,initial.py,bern.cpp} smaller/bounds/check_cross.py; do
        mkdir -p "$path/${f%/*}"
        git -C "$repo" show "$ref:$path/$f" >"$path/$f"
    done
fi
[[ $(git hash-object "$path/reduction/degree/check.py") == d108b68615e9dcc154a6bba2c5700343d0561f3a ]]
[[ $(git hash-object "$path/reduction/degree/initial.py") == d1e82f7322a4604c52f5dd2acb16b6a67f5c48b0 ]]
[[ $(git hash-object "$path/reduction/degree/bern.cpp") == 03fc304ad4c82670cf3a60e4c91bae464b13bad9 ]]
[[ $(git hash-object "$path/smaller/bounds/check_cross.py") == 7c444666423caff6e31f7c0663148f8dd740c47d ]]
# Supply the two varying parameters used by the generalized kernel and counts.
sed -e 's/assert sum(M.values()) == 14/assert sum(M.values()) == POINT_COUNT - 2/' \
    -e 's/k <= 1/k <= MARKED_ORDER/g' \
    "$path/smaller/bounds/check_cross.py" >"$path/smaller/bounds/general.py"
"${CXX:-g++}" -std=c++20 -O3 "$path/reduction/degree/bern.cpp" -o bern
