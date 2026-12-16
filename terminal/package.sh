#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
dest="$(realpath -m "${1:-contact4.tar.xz}")"
cd ..
tar -cJf "$dest" contact4/{README.md,CANDIDATE.md,check.sh,replay.sh,package.sh,join.py,inner.py,upper.py,candidate_check.py,prefetch39.py,certs/*.xz,inner.xz,upper.xz,remaining.json,replay4.log,proof.log}
sha256sum "$dest"
