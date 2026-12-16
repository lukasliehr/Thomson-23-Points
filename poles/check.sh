#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 geometry.py
python3 angular.py pole.json
python3 dual.py pole.json
