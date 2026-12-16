"""Adjacency and univariate intervals for fullerene duals in the old queue."""
import numpy as np,sys,json,os
from pathlib import Path
from itertools import combinations
src=Path(os.environ.get('N23_BASE',os.environ.get('src',Path(__file__).resolve().parents[1])))
sys.path.insert(0,str(src/'maps'))
N=23
I,J=np.triu_indices(N,1)
def adj(g):
    assert len(g)==44 and g[0]==N+63 and all(63<=x<=126 for x in g)
    bits=np.unpackbits(np.frombuffer(g[1:],dtype=np.uint8)-63).reshape(-1,8)[:,2:].flatten()
    assert not any(bits[253:])
    B=np.zeros((N,N),np.int64)
    B[np.tril_indices(N,-1)]=bits[:253]
    return B+B.T

def matching(A,B):
    # Enumerate graph isomorphisms from A to B.
    def links(Q):
        return [sum(1<<int(u) for u in row.nonzero()[0]) for row in Q]
    a,b=links(A),links(B)
    domains=[sum(1<<j for j in range(N) if q.bit_count()==b[j].bit_count()) for q in a]
    perm=[-1]*N
    def dfs(todo,choices):
        if not todo:
            yield tuple(perm)
            return
        i=min(todo,key=lambda t:choices[t].bit_count())
        rest=todo-{i}
        mask=choices[i]
        while mask:
            bit=mask&(-mask);mask-=bit
            j=perm[i]=bit.bit_length()-1
            q=choices.copy()
            for k in rest:
                q[k]&=~bit & (b[j] if a[k]&(1<<i) else ~b[j])
            yield from dfs(rest,q)
    return list(dfs(set(range(N)),domains))

rows=(src/'maps/min5.g6').read_bytes().splitlines()
U=203.930190663
pair=np.zeros((N,N),np.int32)
pair[I,J]=pair[J,I]=np.arange(253,dtype='i')
def match():
    cand={idx:adj(g) for idx,g in enumerate(rows) if max(adj(g).sum(1))==6}
    links={}
    for line,g in enumerate((src/'next/queues/order23-through-six.g6').read_bytes().splitlines()):
        A=adj(g)
        if min(A.sum(1))<5 or max(A.sum(1))>6:continue
        keys=[(idx,M[0]) for idx,B in cand.items() if (M:=matching(A,B))]
        assert len(keys)==1
        idx,m=keys[0]
        assert idx not in links and np.array_equal(A,cand[idx][list(m)][:,list(m)])
        links[idx]=[line,m]
    assert len(links)==38 and 600 in links
    return dict(sorted(links.items()))
class Mesh:
 def __init__(self,idx):
    self.idx=idx
    A=self.A=adj(rows[idx])
    self.d=A.sum(1).astype('i')
    assert all(5<=v<=6 for v in self.d)
    E=self.E=np.flatnonzero(A[I,J]).astype('i')
    R=self.R=np.flatnonzero(1-A[I,J]).astype('i')
    self.F=F=np.array([v for v in combinations(range(N),3) if A[v[0],v[1]]*A[v[0],v[2]]*A[v[1],v[2]]],np.int32)
    assert len(F)==42 and len(E)==63
    self.edgeids=np.searchsorted(E,pair[np.roll(F,-1,1),np.roll(F,1,1)]).astype('i')
    self.sign=np.ones_like(F)
    ij=sorted((f,t) for f in range(42) for t in range(3))
    for k in range(63):
        a,b=np.argwhere(self.edgeids==k)
        self.sign[tuple(b)]=-1
    opp=[]
    for i,j in zip(I[E],J[E]):
        k,l=np.flatnonzero(A[i]*A[j]);opp.append(pair[k,l])
    self.opp=np.array(opp,np.int32)
    assert len(set(opp))==63 and set(opp)<=set(R)
    W=A@A;m=W[I,J];assert np.max(m)==2 and np.all(m[opp]==2)
    lo=np.where(m==0,-1.,2*m*.3122**2/(1.+(m-1)*.808)-1.)
    hi=np.where(m==0,.105,.460);hi[opp]=.5264
    W=W@A;y=W[I,J];hi[(y==1)&(m==0)]=0.
    for b in (-.259,-.690,-.950):
        hi[W[I,J]==0]=b;W=W@A
    assert (W[I,J]>0).all()
    lo[E]=.3122;hi[E]=.808
    self.grid=np.c_[lo,hi]
if __name__=='__main__':
    d=match()
    print('IDs',*d)
    Path('index.json').write_text(json.dumps(d)+'\n')
    for idx in d:
        C=Mesh(idx);print(idx,len(matching(C.A,C.A)))
