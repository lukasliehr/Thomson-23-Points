from branch import *
from cov import params3,pts3,matrix3
from verify import proof,scale
from scipy.optimize import minimize
import lzma
def bounds(C,P,T,polish=9):
    cov=len(P)>1750;f,l,q,b=extract(P[:1561])
    Z=zval(f)
    t=np.linspace(*C.grid[C.R].T,5501).T
    y=((2-2*t)**(-.5)-2*(legvander(t,6)[:,:,1:]*Z[C.R,None,:]).sum(2))
    i=np.searchsorted(C.R,C.opp)
    a,b,c=P[1561:1750].reshape(-1,3).T
    y[i]+=np.minimum(a[:,None]*(1.5-np.sqrt(2+2*t[i]))+c[:,None],b[:,None]*(1.2-np.sqrt(2-2*t[i])))
    pair=y.min(axis=1)
    M=params3(P,C) if cov else params2(P,C)
    mat=matrix3 if cov else matrix2
    ss=(2*np.pi*l[C.F]/C.d[C.F]).sum(axis=1)
    n=27
    X,W,A=pts3(n) if cov else pts2(n)
    V=M@A.T
    floors=V.min(axis=1)
    loc=V<=minimum_filter(V.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
    seeds=[]
    for i in range(42):
        ids=np.flatnonzero(loc[i]);ids=ids[np.argsort(V[i,ids])[:polish]]
        seeds.append(np.resize(W[ids],(polish,3)))
    seeds=np.asarray(seeds)
    delta=np.array([np.pi/3-lo,1.,1.])/(n-1)
    offset=np.indices((3,3,3)).reshape(3,-1).T-1
    for _ in range(11):
        cand=np.clip(seeds[:,:,None,:]+offset*delta,[lo,0.,0.],[np.pi/3,1.,1.])
        vals=np.einsum('ijkl,il->ijk',mat(coords(cand.reshape(-1,3))).reshape(42,polish,27,-1),M)
        seeds=cand[np.arange(42)[:,None],np.arange(polish),vals.argmin(axis=2)]
        floors=np.minimum(floors,vals.min(axis=(1,2)))
        delta*=.5
    for i,D in enumerate(T[C.edgeids]):
        mask=np.any(D!=[.3122,.808],axis=1)
        if not mask.any():continue
        X0=X[((X>=D[:,0]-1.e-10)&(X<=D[:,1]+1.e-10)).all(1)]
        grid=[]
        for j in range(3):grid.append(np.linspace(*D[j],n))
        X1=np.stack(np.meshgrid(*grid,indexing='ij'),axis=-1).reshape(-1,3)
        x,y,z=X1.T;det=1+2*x*y*z-x*x-y*y-z*z
        X1=X1[(1-.81**2)*det>=2*.81**2*(1-x)*(1-y)*(1-z)-1.e-12]
        H=np.vstack([X0,X1]);v=mat(H)@M[i]
        floors[i]=v.min()
        def fun(t):return float((mat(t[None,:])@M[i])[0])
        def cond(t):
            x,y,z=t
            return (1-.81**2)*(1+2*x*y*z-x*x-y*y-z*z)-2*.81**2*(1-x)*(1-y)*(1-z)
        for j in np.argsort(v)[:6]:
            R=minimize(fun,H[j],method='SLSQP',bounds=D.tolist(),constraints=dict(type='ineq',fun=cond),options={'ftol':1.e-12})
            if R.success:floors[i]=min(floors[i],R.fun)
    return pair,floors-ss
def tryone(C,P,cuts,original=None):
    if original is None:
        X=np.rint(P*scale).astype('i8');P=X/scale
    else:X=original
    pairs,fs=bounds(C,P,cell(C,cuts))
    expected=pairs.sum()+fs.sum()-(P[:782]**2).sum()-U
    print('expect',C.idx,cuts,round(expected,8),flush=True)
    if expected<.00005:return None
    floors=np.floor(scale*np.r_[pairs-1.e-7,fs-expected*.72/42]).astype('i8')
    st=time.process_time()
    try:result,n,amt=proof(C,X,floors,cuts=cuts)
    except AssertionError:
        print('node budget',flush=True);return None
    print('proof',C.idx,round(result-U,10),'nodes',n.sum(),'max',n.max(),'secs',round(time.process_time()-st,3),flush=True)
    if result>U:
        return [X.tolist(),floors.tolist()]
def save(idx,tree):
    out=Path('trees');out.mkdir(exist_ok=True)
    p=out/f'{idx}.tree.xz'
    p.write_bytes(lzma.compress(json.dumps(dict(id=idx,tree=tree),separators=(',',':')).encode()))
def attempt(idx,e,m=566):
    C=Mesh(idx);branches=[]
    for s in [1,0]:
        info=np.load(f'child{idx}_{e}_{s}.npz');P=info['P'];cuts=info['cuts'].tolist()
        assert cuts==[[e,s,m]]
        leaf=tryone(C,P,cuts)
        branches.append(leaf)
    if all(branches):
        save(idx,[e,m,*branches]);print('PASS',idx,e,flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:attempt(*map(int,s.split(':')))
