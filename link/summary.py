"""Combine non-overlapping replay logs and check that all indexed files have passed."""
import sys,hashlib
from pathlib import Path
if not __debug__:raise SystemExit('enable assertions')
files={int(p.stem):hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('certs').glob('*.xz')}
lines={}
for src in sys.argv[1:]:
 rows=Path(src).read_text().splitlines()
 assert rows[-1].startswith('PASS records')
 for r in rows:
    if r.startswith('proved '):
        ix=int(r.split()[1]);assert ix not in lines and files[ix]==r.split()[2]
        lines[ix]=r
assert files.keys()==lines.keys()
print(''.join(lines[i]+'\n' for i in sorted(lines)),end='')
print('PASS records',len(lines))
