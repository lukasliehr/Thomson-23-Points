#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd separation && python3 check.py 23)
cd proof
"${CXX:-g++}" -std=c++20 -O3 bern.cpp -o "$work/bern"
python3 pair.py p808k12.json "$work/bern"
python3 verify.py mixed9.json "$work/bern"
if [[ ${1:-} == --extra ]]; then
    python3 pair.py p810s.json "$work/bern"
    python3 verify.py 5180-8100-9.json "$work/bern"
fi
