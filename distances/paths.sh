#!/usr/bin/env bash
# Requires the already established STRONG.md bounds.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d "$PWD/path.XXXXXXXX")
trap 'if [[ -f "$work/path" ]]; then unlink "$work/path"; fi; rmdir "$work"' EXIT
python3 -B - <<'PY'
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("Enable assertions")
b=[None,*map(Q,['.808','.530','.105','-.259','-.690','-.950'])]
for m in [4,5,6]:
 for i in range(1,m):
  u=b[i];v=b[m-i]
  assert u+v>0 and u*v-b[m]>0 and (u*v-b[m])**2<(1-u*u)*(1-v*v)
 print('No third label on tested arc at distance',m,'upper',b[1]+b[m-1]-1)
assert all(b[i]+b[7-i]<0 for i in range(1,7))
print('No graph distance above six')
PY
"${CXX:-g++}" -std=c++20 -O3 path.cpp -o "$work/path"
"$work/path"
