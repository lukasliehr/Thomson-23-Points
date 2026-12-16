#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash check.sh
work=$(mktemp -d "$PWD/ring.XXXXXXXX")
trap 'for name in bern strong; do if [[ -f "$work/$name" ]]; then unlink "$work/$name"; fi; done; rmdir "$work"' EXIT
"${CXX:-g++}" -std=c++20 -O3 ../anchored/proof/bern.cpp -o "$work/bern"
"${CXX:-g++}" -std=c++20 -O3 strong.cpp -o "$work/strong"
python3 -B checkring.py pent.json "$work/bern" 5 775
python3 -B checkring.py hex.json "$work/bern" 6 783
"$work/strong"
