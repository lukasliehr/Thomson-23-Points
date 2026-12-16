"""Enumerate disks of shared faces after a search for a smaller set of canonical quadrilaterals."""
from exchange import *
from itertools import combinations as choose
from collections import Counter
import os
def face_disks(removed):
 faces=[v for v in choose(range(23),3) if edges(v)<=set(E)-set(removed)]
 assert len(faces)==28
 V=[sum(1<<j for j in v)for v in faces]
 B=[sum(1<<j for j,y in enumerate(V) if (x&y).bit_count()==2) for x in V]
 seedset={v:sum(1<<i for i,vv in enumerate(faces) if v in vv)for v in range(23)}
 essential=sum({n for n in seedset.values() if n.bit_count()==1})
 def valid(mask):
    l=mask&-mask;done=0
    while l:
        f=l&-l;done|=f
        l=(l|B[f.bit_length()-1])&mask&~done
    return mask==done
 best=None;res=None;count=0
 for subset in choose([1<<j for j in range(28) if not essential>>j&1],7):
    n=(1<<28)-1-sum(subset)
    if not valid(n) or not all(n&e for e in seedset.values()):continue
    D=[f for j,f in enumerate(faces)if n>>j&1]
    ec=Counter(e for f in D for e in edges(f))
    border={x for x,c in ec.items() if c==1}
    degree=Counter(v for e in border for v in e)
    assert len(ec)==43 and len(degree)==23 and set(degree.values())=={2}
    path=[0]
    while len(path)<23:
        path.append(min(v for v in range(23) if v not in path and key(path[-1],v) in border))
    code=''.join(str(sum(v in f for f in D)) for v in path)
    F=triangulate(code,path);assert {tuple(sorted(v)) for v in F}==set(D)
    dep=min(order(F,k)[0]for k in range(21))
    count+=1
    if not best or dep<best:best=dep;res=(path,code)
 return count,best,res
if __name__=="__main__":
 file=Path('known.json')
 if file.is_file():m={int(k):{int(n):x for n,x in v.items()} for k,v in json.loads(file.read_text()).items()}
 else:
    m=lookup();file.write_text(json.dumps(m))
 Q={i:m[i] for i in W if i not in (3997,)}
 R=[n for n in unique(Q,7)if independent(n)]
 for j,n in enumerate(sorted(R)):
    print('cover',j,edgeset(n),flush=True)
    opt={i:sorted([x for x in Q[i] if not x&~n],key=lambda t:(t.bit_count(),t)) for i in Q}
    print('assignments',[(i,len(u),u[0].bit_count()) for i,u in opt.items()],flush=True)
    d,b,r=face_disks(edgeset(n))
    print('disks',d,b,r,flush=True)
    if not r:continue
    path,code=r
    embed={str(i):Q[i][u[0]] for i,u in opt.items()};embed['1755']=old[1755]['chart_to_queue']
    Path('seven%d.json'%j).write_text(json.dumps(dict(code=code,boundary=path,embeddings=embed),separators=(',',':'),sort_keys=True)+'\n')
