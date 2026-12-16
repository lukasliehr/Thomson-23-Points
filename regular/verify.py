"""Directed proof over all nonedges and faces. No optimizer in the verification."""
from mesh import *
import time,ctypes as ct
from fractions import Fraction as Q
import lzma,struct
if not __debug__:raise RuntimeError('Assertions required')
scale=1<<36
def ranges(C):
    a=Q(3122,10000);b=Q(808,1000);A=C.A;M=A@A
    cap=np.zeros((253,2),dtype=np.int64)
    walks=[M]
    for _ in range(4):walks.append(walks[-1]@A)
    for p,(i,j) in enumerate(zip(I,J)):
        m=int(M[i,j])
        if A[i,j]:
            lo,hi=a,b
        else:
            lo=2*m*a*a/(1+(m-1)*b)-1 if m else Q(-1)
            if p in C.opp:hi=Q(5264,10000)
            elif m:hi=Q(460,1000)
            elif walks[1][i,j]>1:hi=Q(105,1000)
            elif walks[1][i,j]:hi=0
            elif walks[2][i,j]:hi=Q(-259,1000)
            elif walks[3][i,j]:hi=Q(-690,1000)
            else:hi=Q(-950,1000)
        cap[p]=lo*10**6//1,-((-hi*10**6)//1)
    assert np.all(cap[:,0]<=cap[:,1]) and (cap[:,0]>=-1000000).all() and (cap[:,1]<=808000).all()
    return cap
def labels(C):
    assert C.F.shape==(42,3) and np.all(C.A[C.F,np.roll(C.F,-1,axis=1)])
    assert len(set(map(tuple,C.F)))==42
    for v in range(N):
        nbr=set(np.flatnonzero(C.A[v]))
        assert 5<=len(nbr)<=6
        assert all(len(nbr&set(np.flatnonzero(C.A[j])))==2 for j in nbr)
        visited={min(nbr)}
        while True:
            new=visited|{j for i in visited for j in nbr if C.A[i,j]}
            if new==visited:break
            visited=new
        assert visited==nbr
    for i,p in enumerate(C.E):
        sel=C.edgeids==i
        assert sel.sum()==2 and sorted(C.sign[sel])==[-1,1]
        for j,k in np.argwhere(sel):
            assert set(C.F[j])-{C.F[j,k]}=={I[p],J[p]}
    assert sorted(np.r_[C.E,C.R])==list(range(253))
    return np.ascontiguousarray(np.r_[np.c_[I,J].ravel(),C.F.ravel(),C.edgeids.ravel(),C.sign.ravel(),C.E,C.R],dtype=np.int32)
def proof(C,coeff,floor,start=0,last=42,cap=3000000,cuts=()):
    base=labels(C);rng=ranges(C)
    for e,sg,t in cuts:
        assert 0<=e<63 and sg in (0,1)
        p=C.E[e]
        assert int(rng[p,0])<1000*t<int(rng[p,1])
        rng[p,sg]=1000*t
        if sg==0 and t>=528:
            # At .498 and above the unique opposite pair must cross this very edge.
            # Mixed crossing then gives r+s<1.02552, incompatible with s>=.528.
            assert len(set(C.opp))==63 and set(C.opp)<=set(C.R)
            rng[C.opp[e],1]=min(498000,rng[C.opp[e],1])
    assert coeff.shape in ((1561,),(1750,),(2695,)) and floor.shape==(232,)
    assert all(x.dtype==np.int64 and x.flags.c_contiguous and np.max(x)<2**48 and np.min(x)>-2**48 for x in (coeff,floor))
    assert np.min(coeff[805:1183])>=0
    opp=np.full(190,-1,dtype='i')
    if len(coeff)>1561:
        assert len(set(C.opp))==63 and set(C.opp)<=set(C.R)
        for e,p in enumerate(C.E):
            k,l=np.flatnonzero(C.A[I[p]]*C.A[J[p]])
            assert (I[C.opp[e]],J[C.opp[e]])==(k,l)
            opp[np.searchsorted(C.R,C.opp[e])]=e
    if len(coeff)==2695:check_cov(C,coeff[1939:].reshape(126,6))
    count=np.zeros(232,dtype='i8');amount=np.zeros(232)
    lib=ct.CDLL('./directed.so');f=lib.prove
    f.argtypes=[ct.c_void_p]*6+[ct.c_longlong,ct.c_int,ct.c_int,ct.c_void_p,ct.c_int];f.restype=ct.c_double
    result=f(*(a.ctypes.data for a in (base,coeff,rng,floor,count,amount)),cap,start,last,opp.ctypes.data if len(coeff)>1561 else None,int(len(coeff)==2695))
    assert np.isfinite(result) and np.isfinite(amount).all() and np.max(count[190:])<=cap
    assert (count[:190]>0).all()
    return result,count,amount
def check_cov(C,W):
    # Integer Gram form on 2d coordinates, restricted by sum(angle deviations)=0.
    for i in range(23):
        ids=np.flatnonzero(C.F.flatten()==i)
        n=len(ids);assert n==C.d[i]
        U=sorted({C.edgeids[f,j] for f,k in zip(ids//3,ids%3) for j in range(3) if j!=k})
        assert len(U)==n
        H=np.zeros((2*n,2*n),object)
        for a,w in enumerate(ids):
            f,j=divmod(w,3)
            x=n+U.index(C.edgeids[f,(j+1)%3])
            y=n+U.index(C.edgeids[f,(j+2)%3])
            for coef,(r,t) in zip(W[w],[(a,a),(x,x),(y,y),(x,y),(a,x),(a,y)]):
                H[r,t]+=int(coef)
                if r!=t:H[t,r]+=int(coef)
        Y=np.zeros((2*n,2*n-1),object)
        Y[:n-1,:n-1]=np.eye(n-1,dtype=int)
        Y[n-1,:n-1]=-1
        Y[n:,n-1:]=np.eye(n,dtype=int)
        M=(Y.T@H@Y).tolist()
        prev=1
        for r in range(2*n-1):
            p=M[r][r];assert type(p)==int and p>0
            for j in range(r+1,2*n-1):
                for k in range(j,2*n-1):
                    M[j][k],rem=divmod(M[j][k]*p-M[r][j]*M[r][k],prev);assert rem==0
            prev=p
def load(path):
    raw=lzma.decompress(Path(path).read_bytes());x=np.frombuffer(raw,'<i8')
    assert len(x) in (1794,1983,2928)
    return int(x[0]),x[1:-232],x[-232:]
def unpack_tree(path):
    tree=json.loads(lzma.decompress(Path(path).read_bytes()))
    idx=tree['id']
    C=Mesh(idx);start=time.process_time()
    count=0;nodes=0
    def visit(t,cuts):
        nonlocal count,nodes
        if len(t)==4:
            e,m,left,right=t
            assert type(e)==int and type(m)==int and 0<=e<63 and 312<m<808
            return min(visit(left,cuts+[(e,1,m)]),visit(right,cuts+[(e,0,m)]))
        assert len(t)==2 and all(type(v)==int for row in t for v in row)
        X,F=map(lambda row:np.array(row,dtype=np.int64),t)
        r,n,a=proof(C,X,F,cuts=cuts)
        assert Q(r)>Q('203.930190663') and np.all(n>0)
        count+=1;nodes+=n.sum()
        return r
    lower=visit(tree['tree'],[])
    print('PASS tree',idx,'leaves',count,'nodes',nodes,'lower',round(lower,12),'cpu',round(time.process_time()-start,3),flush=True)
    return idx
def replay(path):
    idx,X,F=load(path)
    st=time.process_time()
    r,n,a=proof(Mesh(idx),X,F)
    assert Q(r)>Q('203.930190663') and np.all(n>0)
    print('PASS',idx,'lower',round(r,12),'pairnodes',n[:190].sum(),'facenodes',n[190:].sum(),'cpu',round(time.process_time()-st,3),flush=True)
if __name__=='__main__':
    expected=match()
    seen=set()
    for path in sys.argv[1:]:
        if str(path).endswith('.tree.xz'):idx=unpack_tree(path)
        else:
            idx,X,F=load(path);replay(path)
        assert idx in expected and idx not in seen
        seen.add(idx)
    print('covered',len(seen),'remaining',sorted(set(expected)-seen))
    if os.environ.get('WRITE_QUEUE'):
        remain=set(expected)-seen
        graphbytes=(src/'next/queues/order23-through-six.g6').read_bytes().splitlines()
        Path('remaining.g6').write_bytes(b''.join(graphbytes[expected[k][0]]+b'\n' for k in sorted(remain)))
        Path('matched.json').write_text(json.dumps({k:expected[k] for k in sorted(seen)})+'\n')
