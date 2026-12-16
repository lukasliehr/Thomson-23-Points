"""Reconstruct selected full hull cells, including their 43-input orientation charts.
This generates open tasks, not exclusions."""
from pathlib import Path
from itertools import combinations
from collections import deque
from fractions import Fraction as Q
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'maps'))
from obstruction import graph
if not __debug__:raise RuntimeError('Assertions required')
rows=(here.parent/'maps/min5.g6').read_text().splitlines()
meta=json.loads((here.parent/'candidate/graph.json').read_text())
slabs=json.loads((here.parent/'candidate/open-slabs.json').read_text())
def key(i,j):return tuple(sorted([i,j]))
def encode(A):
    intervals=[]
    for i,j in combinations(range(23),2):
        m=len(A[i]&A[j])
        lo=Q('.3122') if j in A[i] else 2*m*Q('.3122')**2/(1+(m-1)*Q('.808'))-1 if m else Q(-1)
        hi=808 if j in A[i] else (338 if m==0 else 515 if m==1 else 530)
        intervals.append([i,j,int(lo*10**9//1),hi*10**6])
    return intervals
def orient(A,seed):
    # Traverse the dual and orient every face consistently.
    work=deque([(seed,0)]); seen={};inputs=[];parent=[];labels=set()
    lev={}
    while work:
        (i,j,k),depth=work.popleft()
        F=tuple(sorted((i,j,k)))
        if F in seen:
            assert seen[F] in [(i,j,k),(j,k,i),(k,i,j)]
            continue
        if not labels:
            inputs=[key(i,j),key(i,k),key(j,k)]
            labels.update((i,j,k))
        else:
            assert i in labels and j in labels
            if k not in labels:
                inputs.extend([key(i,k),key(j,k)])
                labels.add(k);parent.append((i,j,k))
        seen[F]=(i,j,k);lev[F]=depth
        for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
            W=A[a]&A[b];assert len(W)==2 and c in W
            l,=W-{c}
            work.append(((b,a,l),depth+1))
    assert len(labels)==23 and len(seen)==42 and len(set(inputs))==len(inputs)==43 and len(parent)==20
    D={tuple(sorted(f)) for f in seen}
    assert D=={(i,j,k) for i,j,k in combinations(range(23),3) if j in A[i] and k in A[i]&A[j]}
    W={(i,j):k for a,b,c in seen.values() for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]}
    assert len(W)==126
    hinges=[(i,j,W[i,j],W[j,i]) for i,j in sorted(W) if i<j]
    out=[(i,j) for i,j,k,l in hinges if (i,j) not in inputs]
    assert len(out)==20
    return (max(lev.values()),sum(lev.values())),dict(seed=seed,inputs=inputs,additions=parent,
         closure_edges=out,faces=list(seen.values()),hinges=hinges)
def build(id):
    B=graph(rows[id])
    perm=list(range(23))
    if id==600:perm=[1,12,2,16,11,20,9,21,3,18,17,6,19,10,4,14,15,8,22,7,5,13,0]
    assert sorted(perm)==list(range(23))
    A=[{j for j in range(23) if perm[j] in B[perm[i]]} for i in range(23)]
    if id==600:
        assert all((j in A[i])==bool(meta['adjacency'][i][j]) for i in range(23) for j in range(23))
    choices=[orient(A,(i,j,k)) for i,j,k in combinations(range(23),3) if j in A[i] and k in A[i]&A[j]]
    score,chart=min(choices,key=lambda a:a[0])
    data=dict(index=id,graph6=rows[id],local_to_graph6=perm,product_bounds_e9=encode(A),chart=chart)
    if id==600:data['open_slabs']=slabs
    return data
for i in (486,600,744):
    data=build(i); text=json.dumps(data,separators=(',',':'),sort_keys=True)+'\n'
    path=here/f'hull-{i}.json'
    if '--write' in sys.argv:path.write_text(text)
    assert path.read_text()==text
    print(i,'PASS hull chart. 43 inputs, 20 closure edges, 63 hinges. Exclusion pending.')
