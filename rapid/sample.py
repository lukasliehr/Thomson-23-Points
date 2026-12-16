"""Numerical cross-check of selected compressed records using both implementations."""
from check import *
import check as direct
import random
def sample():
 r=random.Random(2360018)
 selected={5081,5111,5076,5069,5190,5177}
 selected.update(r.sample(range(5214),15))
 for row in simple():
    if row[1] in selected:yield row
 for p in [Path('trees')/f'{i}.xz'for i in [1750,2188,2466,2490,1281,530,2219,5656,4211]]:
    if not p.exists():continue
    z=list(tree(p))
    for k in r.sample(range(len(z)),min(4,len(z))):yield z[k]
def go(row):
 i,j,g,grid,w=row
 ans=[]
 for ev in direct.ops:
    v=np.zeros(5)
    tick=time.process_time()
    ok=ev(g,w.ctypes.data,v.ctypes.data,grid.ctypes.data)
    dt=time.process_time()-tick
    ans.append([ok,v[0],v[1],dt])
 a,b=ans
 assert a[0]==1 and b[0]==1 and abs(a[2]-b[2])<1e-10
 return i,j,*a[1:],*b[1:]
if __name__=='__main__':
 with mp.Pool(int(os.environ.get('JOBS',3)),initializer=init) as p:
    results=list(p.imap_unordered(go,list(sample())))
 print('PASS scalar and vector',len(results),'minimum',min(min(r[2],r[5])for r in results),'CPU scalar',sum(r[-1]for r in results),'vector',sum(r[4]for r in results))
