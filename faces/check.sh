#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-g++}" -std=c++20 -O3 cap.cpp -o "$tmp/cap"
python -B checkcap.py w810.json "$tmp/cap"
python -B checkstar.py angle upper10.json upper9.json share
