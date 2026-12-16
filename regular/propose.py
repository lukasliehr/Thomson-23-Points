from cov import *
from verify import proof,scale
from scipy.optimize import minimize
from scipy.ndimage import minimum_filter
import lzma
def bounds(C,P,polish=0):
    alt=len(P)>1561
    f,l,q,b=extract(P[:1561])
    Z=zval(f)
    t=np.linspace(*C.grid[C.R].T,3501).T
    y=((2-2*t)**(-.5)-2*(legvander(t,6)[:,:,1:]*Z[C.R,None,:]).sum(2))
    if alt:
        i=np.searchsorted(C.R,C.opp)
        a,b,c=P[1561:1750].reshape(-1,3).T
        y[i]+=np.minimum(a[:,None]*(1.5-np.sqrt(2+2*t[i]))+c[:,None],b[:,None]*(1.2-np.sqrt(2-2*t[i])))
    pair=y.min(axis=1)
    cov=len(P)>1750;M=params3(P,C) if cov else params2(P,C) if alt else params(P,C);ss=(2*np.pi*l[C.F]/C.d[C.F]).sum(axis=1)
    n=27
    X,W,A=pts3(n) if cov else pts2(n) if alt else pts(n);V=M@A.T
    floors=V.min(axis=1)
    if polish:
        loc=V<=minimum_filter(V.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
        for i in range(42):
            ids=np.flatnonzero(loc[i]);ids=ids[np.argsort(V[i,ids])[:polish]]
            def fun(y):return float(((matrix3 if cov else matrix2 if alt else matrix)(coords(y[None,:]))@M[i])[0])
            for t0 in ids:
                r=minimize(fun,W[t0],method='L-BFGS-B',bounds=[(lo,np.pi/3),(0,1),(0,1)],options={'ftol':1e-14})
                floors[i]=min(floors[i],r.fun)
    return pair,floors-ss
def tryone(idx,prefix='s',polish=2,part=42,slack=None):
    C=Mesh(idx)
    if Path(f'{prefix}{idx}.npz').exists():
        d=np.load(f'{prefix}{idx}.npz')
        X=np.rint(scale*np.r_[d['raw'][:1750],d['t'],d['a'].ravel(),d['z'].ravel()]).astype('i8')
        P=d['raw']
    else:
        X=np.rint(np.load(f'{prefix}{idx}.npy')*scale).astype('i8')
        P=X/scale
    pair,fs=bounds(C,P,polish)
    expected=pair.sum()+fs.sum()-(P[:782]**2).sum()-U
    if slack is None:slack=max(1e-5,expected*.64/42)
    floors=np.floor(scale*np.r_[pair-1.e-7,fs-slack]).astype('i8')
    print('expect',idx,expected,'slack',slack,flush=True)
    st=time.process_time()
    result,n,y=proof(C,X,floors,last=part)
    print('result',idx,result-U,'nodes',n[:190].sum(),n[190:].sum(),'max',n[190:].max(),'cpu',round(time.process_time()-st,3),flush=True)
    if part<42:
        print(n[190:190+part],y[190:190+part]-fs[:part],flush=True);return
    if result>U:
        Path('certs').mkdir(exist_ok=True)
        Path(f'certs/{idx}.xz').write_bytes(lzma.compress(np.r_[np.int64(idx),X,floors].astype('<i8').tobytes()))
    return result
if __name__=='__main__':
    for idx in sys.argv[1:]:tryone(int(idx),os.environ.get('P','s'),int(os.environ.get('POLISH',2)),int(os.environ.get('PART',42)))
