#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d "$PWD/mixed.XXXXXXXX")
trap 'if [[ -f "$work/bern" ]]; then unlink "$work/bern"; fi; rmdir "$work"' EXIT
"${CXX:-g++}" -std=c++20 -O3 ../anchored/proof/bern.cpp -o "$work/bern"
python3 -B checkmix.py "$work/bern"
