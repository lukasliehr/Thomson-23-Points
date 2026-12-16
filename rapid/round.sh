#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
label=$1
shift
nice -n 10 python -B condense.py "${JOBS:-3}" > logs/condense"$label" 2>&1 || { tail logs/condense"$label"; exit 1; }
python -B - "$@" <<'PY' > logs/keys"$label"
from pathlib import Path
import sys
a=set()
for v in sys.argv[1:]:
 s=Path("logs/repeat"+v).read_text().splitlines();assert s[-1].startswith("PASS trees")
 a.update(int(r.split()[1])for r in s if r.startswith("proved "))
print(*sorted({int(p.stem)for p in Path("trees").glob("*.xz")}-a),sep='\n')
PY
cat logs/keys"$label"|xargs
test -n "$(cat logs/keys"$label")"
nice -n 10 python -B check.py trees $(cat logs/keys"$label") >logs/repeat"$label" 2>&1 || { tail logs/repeat"$label";exit 1; }
tail -n2 logs/repeat"$label"
