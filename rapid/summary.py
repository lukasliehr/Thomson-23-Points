"""Check that the replay ledger accounts for every byte stream once."""
from pathlib import Path
import hashlib,sys
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
files={'s':sha(Path('simple.xz'))}
files.update({p.stem:sha(p) for p in Path("trees").glob("*.xz")})
rows={}
for name in sys.argv[1:]:
 s=Path(name).read_text().splitlines();assert s[-1].startswith('PASS ')
 for q in s:
    if q.startswith("proved "):
        _,i,h,n,b,v,t,k=q.split()
        assert i not in rows and h==files[i] and float(v)>0 and int(n)>0 and int(b)>0
        rows[i]=q
assert set(files)==set(rows)
for i in sorted(rows,key=lambda j:int(j) if j!='s' else -1):
 print(rows[i])
print('PASS',len(rows)-1,'trees and direct stream')
