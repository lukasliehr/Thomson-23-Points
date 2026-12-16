"""Audit input keys and report every residual row."""
import os,sys,collections
from pathlib import Path
src=Path(os.environ.get("N23_BASE",os.environ.get("src",Path(__file__).resolve().parents[1])))
sys.path.insert(0,str(src/'maps'))
from probe import adj
import numpy as np
if not __debug__: raise RuntimeError("Enable assertions")
queue=(src/'next/queues/order23-through-six.g6').read_bytes().splitlines()
assert len(queue)==len(set(queue))==8746
def audit(q,file):
    rem=Path(file).read_bytes().splitlines()
    open_set=set(rem)
    assert rem==[x for x in q if x in open_set]
    print(file,'input',len(q),'excluded',len(q)-len(rem),'remaining',len(rem))
    return rem
def stat(q):
    c=collections.Counter()
    for x in q:
        d=adj(x).sum(1)
        c[int((d==4).sum()+np.maximum(d-6,0).sum())]+=1
    return c
rem=queue
for name in sys.argv[1:]:
    rem=audit(rem,name)
r=stat(rem);a=stat(queue)
print('defect,original,excluded,remaining')
for k in sorted(a):print(k,a[k],a[k]-r[k],r[k],sep=',')
