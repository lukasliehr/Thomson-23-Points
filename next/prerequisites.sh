#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
export src="$PWD" N23_BASE="$PWD" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
bash initial.sh
python3 -B targets/make.py
bash distances/replay.sh
(cd angles && python3 -B replay_angles.py "${JOBS:-3}" anon.json peak.json low.json high.json deg.json)
python3 -B angles/d3/check.py
bash endgame/check.sh
bash alternatives/check.sh
echo 'PASS structural and local inputs. This run omits the core enumeration.'
