#!/usr/bin/env bash
# Requires the independent covering and pair bounds at 0.81.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../references/study/counts/ref/bern.cpp
if [ ! -f "$src" ]; then src=counts/ref/bern.cpp; fi
"${CXX:-g++}" -std=c++20 -O3 "$src" -o "$tmp/bern"
sed 's/constexpr int n=25/constexpr int n=29/' "$src" > "$tmp/bern28.cpp"
"${CXX:-g++}" -std=c++20 -O3 "$tmp/bern28.cpp" -o "$tmp/bern28"
python check_delaunay.py "$tmp/bern" "$tmp/bern28"
