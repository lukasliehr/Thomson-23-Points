#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d "$PWD/replay.XXXXXXXX")
trap 'if [[ -f "$work/branch" ]]; then unlink "$work/branch"; fi; rmdir "$work"' EXIT
python3 -B scalars.py
"${CXX:-g++}" -std=c++20 -O3 branch.cpp -o "$work/branch"
"$work/branch" 0 193
"$work/branch" 1 498
