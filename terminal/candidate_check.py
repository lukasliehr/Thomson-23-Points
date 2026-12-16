"""Replay a sequence of orbit-wise bounds against the archived queue and the open slabs."""
from fractions import Fraction
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import sys,os,ctypes as ct,time,lzma,json,hashlib
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ['N23_BASE'])
graphs=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
line=graphs[1755]
A=np.zeros((23,23),dtype=np.int32)
assert len(line)==44 and line[0]==86
for j in range(23):
    for i in range(j):
        k=j*(j-1)//2+i
        A[i,j]=A[j,i]=(line[1+k//6]-63)>>(5-k%6)&1
edges=[(i,j) for i,j in combinations(range(23),2) if A[i,j]]
assert len(edges)==63
with lzma.open(base/'stage3/remaining/charts.jsonl.xz') as f:
    chart=next(q for q in map(json.loads,f) if q['queue_index']==1755)
perm=chart['chart_to_queue']
assert sorted(perm)==list(range(23)) and chart['min5_index']==600
meta=json.loads((base/'candidate/graph.json').read_text())
slabs=json.loads((base/'chamber/open-slabs.json').read_text())
assert len(slabs)==17 and chart['exterior']==slabs
assert all(A[perm[i],perm[j]]==meta['adjacency'][i][j] for i in range(23) for j in range(23))
def idx(pair):return edges.index(tuple(sorted(perm[v] for v in pair)))
for p in meta['automorphisms']:
    assert sorted(p)==list(range(23))
    assert all(A[perm[i],perm[j]]==A[perm[p[i]],perm[p[j]]] for i in range(23) for j in range(23))
group={}
for k in range(37,48):
    o=meta['pair_orbits'][k]
    group[k]={idx([p[v] for v in o['pair']]) for p in meta['automorphisms']}
    assert group[k]=={idx(q) for q in o['entries']}
assert set.union(*group.values())==set(range(63)) and sum(map(len,group.values()))==63
for d in slabs:
    assert idx(d['pair']) in group[d['orbit']] and d['direction'] in ('<=','>=')
lib=ct.CDLL('./cuts.so');tester=lib.onbox
tester.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];tester.restype=ct.c_int
def leaves(tree,X):
    assert type(tree)==list
    if len(tree)==4:
       e,m,l,h=tree
       assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
       lo=X.copy();hi=X.copy();lo[e,1]=m;hi[e,0]=m
       yield from leaves(l,lo);yield from leaves(h,hi)
    else:
       assert len(tree)==4952 and all(type(y)==int and abs(y)<2**31 for y in tree)
       yield np.array(tree,dtype='<i4'),X
def prove(args):
    w,X=args;t=time.process_time()
    z=np.zeros(5)
    assert w.flags.c_contiguous and X.flags.c_contiguous and X.dtype==w.dtype==np.dtype('<i4')
    assert tester(line,w.ctypes.data,z.ctypes.data,X.ctypes.data)
    assert np.isfinite(z).all() and z[0]>0 and min(z[2:4])>0
    return z[0],int(z[2]+z[3]),time.process_time()-t
def passes(Y,index):
    d=slabs[index];e=idx(d['pair']);target=Fraction(d['boundary_e9'],10**9)
    if d['direction']=='<=':return Fraction(int(Y[e,0]),1024)>target
    return Fraction(int(Y[e,1]),1024)<target
def plan(rows):
    X=np.tile(np.array([542,828],dtype='<i4'),(63,1))
    steps=[]
    for j,cells,tree in rows:
        assert type(j)==int and 0<=j<17
        d=slabs[j];k=d['orbit'];e=idx(d['pair'])
        assert len(cells)==63 and all(len(row)==2 and all(type(y)==int and 319<=y<=828 for y in row) and row[0]<row[1] for row in cells)
        Y=np.array(cells,dtype='<i4')
        b=int(d['direction']=='<=');m=Y[e,b]
        assert X[e,0]<m<X[e,1]
        Q=X.copy();Q[e,b]=m
        # The proof root covers the current domain with this one extra restriction.
        assert (Y[:,0]<=Q[:,0]).all() and (Y[:,1]>=Q[:,1]).all()
        steps.append((j,k,d['direction'],int(m),list(leaves(tree,Y))))
        # Every orbit image can be moved to the selected edge. All prior intervals are invariant.
        for h in group[k]:
            assert np.array_equal(X[h],X[e])
        X[list(group[k]),1-b]=m
    return X,steps
if __name__=='__main__':
    source=Path(sys.argv[1]).read_bytes()
    X,steps=plan(json.loads(lzma.decompress(source)))
    todo=[z for *_,batch in steps for z in batch]
    with Pool(int(os.environ.get("JOBS",3))) as pool:
        result=pool.map(prove,todo,chunksize=1)
    print('sha256',hashlib.sha256(source).hexdigest())
    print('comparison orbit side cutoff/1024 leaves excess boxes CPU')
    r=0
    for j,k,side,m,batch in steps:
       a=result[r:r+len(batch)];r+=len(batch)
       print(j,k,side,m,len(batch),'%.14g'%min(x[0] for x in a),sum(x[1] for x in a),round(sum(x[2] for x in a),5))
    print('orbit necessary_dyadic_numerators')
    for k,g in group.items():print(k,*X[min(g)])
    completed=[j for j in range(17) if passes(X,j)]
    assert r==len(todo) and completed==[9,11]
    print('PASS comparisons',completed,'leaves',r,'CPU',round(sum(x[2] for x in result),5))
