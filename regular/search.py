from mesh import *
import ctypes as ct, time,sys
from scipy.optimize import fmin_l_bfgs_b
from numpy.polynomial.legendre import legvander
from numpy.polynomial.chebyshev import chebvander
from functools import lru_cache
import math
np.set_printoptions(precision=7,suppress=True)
S=19
power=[0,11,17,22,26,30,34]
def zval(f):
    return np.add.reduceat(f[:,I]*f[:,J],power[:-1],axis=0).T
def angleD(t):
    x=t
    y=np.roll(t,-1,axis=-1);z=np.roll(t,1,axis=-1)
    D=np.sqrt(1-x*x-y*y-z*z+2*x*y*z)
    alpha=np.arccos((x-y*z)/np.sqrt((1-y*y)*(1-z*z)))
    J=(1+x-y-z)/D
    return alpha,J
def hbase(s):
    x=(.808-s)/.4958
    return np.stack([x*x,x**4]+[np.maximum(0,(k-s)/(k-.3122))**2 for k in (.47,.51,.56,.63)],-1)
def matrix(X):
    a,j=angleD(X)
    u=1/(2*np.sqrt(2-2*X))
    p=-legvander(X,6)[...,1:]
    q=-j[...,None]*hbase(X)
    r=chebvander((X-.56)/.26,6)[...,1:]
    M=np.concatenate([a[...,None],p,q,r],axis=-1).reshape(len(X),-1)
    return np.ascontiguousarray(np.c_[u.sum(axis=1),M])
def coords(w):
    s,x,y=w.T
    z=np.pi-3*s
    aa=s+z*x
    bb=s+z*(1-x)*y
    return 1-((1-.808)/np.sin(s)**2)[:,None]*np.sin(np.stack([aa,bb,np.pi-aa-bb],axis=-1))**2
lo=np.arcsin(np.sqrt((1-.808)/(2*(1-.81**2))))
@lru_cache(None)
def pts(n):
    w=np.stack(np.meshgrid(np.linspace(lo,np.pi/3,n),np.linspace(0,1,n),np.linspace(0,1,n),indexing='ij'),axis=-1).reshape(-1,3)
    X=coords(w)
    return X,w,matrix(X)
@lru_cache(None)
def libs():
    lib=ct.CDLL('./oracle.so');ev=lib.evaluate
    ev.argtypes=[ct.c_void_p]*6+[ct.c_int,ct.c_double,ct.c_void_p];ev.restype=ct.c_double
    ld=ct.CDLL('./deeper.so');prop=ld.minimize
    prop.argtypes=[ct.c_void_p]*2+[ct.c_int]*3+[ct.c_double,ct.c_int,ct.c_void_p]
    prop.restype=ct.c_double
    return ev,prop
def init(C):
    data=json.loads((src/'angles/low.json').read_text())
    from itertools import combinations_with_replacement
    pairs=list(combinations_with_replacement([4,5,6],2))
    qp=[pairs.index(tuple(sorted(C.d[[I[a],J[a]]]))) for a in C.E]
    q=np.array(data['H'])[qp]*1.e-12
    b0=np.array(data['B']).reshape(6,3,6)[np.array(qp)[C.edgeids],C.d[C.F]-4]*1.e-12
    bb=np.zeros((63,6));b=np.zeros_like(bb)
    np.add.at(bb,C.edgeids,b0)
    np.add.at(b,C.edgeids,-.5*b0*C.sign[...,None])
    cof=np.zeros((253,7));cof[C.E,1:]=bb
    ff=np.zeros((34,23))
    val=libs()[1](C.grid.ctypes.data,ff.ctypes.data,160,280,400,.025,3,cof.ctypes.data)
    l=np.array(data['lam'])[C.d-4]*1.e-12
    return np.concatenate([ff.ravel(),l,q.ravel(),b.ravel()]),val
def extract(P):
    return P[:782].reshape(34,23),P[782:805],P[805:1183].reshape(63,6),P[1183:].reshape(63,6)
def params(P,C):
    f,l,q,b=extract(P)
    Z=zval(f)
    M=np.concatenate([l[C.F][...,None],Z[C.E[C.edgeids]],q[C.edgeids],b[C.edgeids]*C.sign[...,None]],axis=-1)
    return np.c_[np.ones(42),M.reshape(42,-1)]
def obj(P,C,npair=256,nface=19):
    f,l,q,b=extract(P)
    M=params(P,C)
    vals=M@pts(nface)[2].T
    t=np.linspace(*C.grid[C.R].T,npair).T
    z=zval(f)[C.R]
    ab=((2-2*t)**(-.5)-2*(legvander(t,6)[:,:,1:]*z[:,None,:]).sum(2)).min(axis=1)
    return -U-(f*f).sum()-2*np.pi*l.sum()+ab.sum()+vals.min(axis=1).sum()
def one(C,iters=7,path=None,sc=None,verbose=False):
    st=time.monotonic();ev,_=libs();P,initial=init(C)
    base=np.ascontiguousarray(np.r_[np.c_[I,J].ravel(),C.F.ravel(),C.edgeids.ravel(),C.sign.ravel(),C.E,C.R],dtype=np.int32)
    if verbose:print('init',C.idx,initial,obj(P,C),flush=True)
    fac=np.ones((34,23))
    fac[power[:-1]]=(.025/np.array([.55,.44,.329,.230,.139,.070]))[:,None]
    s=[.032,.08,.019] if sc is None else sc
    scales=np.r_[fac.ravel(),np.repeat(s[0],23),np.repeat(s[1],378),np.repeat(s[2],378)]
    def bounds(lo,hi,n):return [(lo,hi)]*n
    box=bounds(None,None,782)+bounds(-5/s[0],5/s[0],23)+bounds(0,2/s[1],378)+bounds(-1/s[2],1/s[2],378)
    evergreen=pts(5)[2]
    active=[evergreen]*42
    for it in range(iters):
        npair=[40,48,64,80,88,96,112,128,160][min(it,8)]
        t=np.linspace(*C.grid[C.R].T,npair).T
        pair=-2*legvander(t,6);pair[:,:,0]=1/np.sqrt(2-2*t);pair=np.ascontiguousarray(pair)
        # Activate candidate minima on a dense face grid.
        n=[7,10,12,16,19,23,26,29,33][min(it,8)]
        _,_,M=pts(n)
        Y=params(P,C)
        V=Y@M.T
        from scipy.ndimage import minimum_filter
        loc=V<=minimum_filter(V.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
        for k in range(42):
            prior=active[k]; a=prior@Y[k]
            ids=np.argsort(V[k])[:125]
            sel=np.flatnonzero(loc[k]);ids=np.union1d(ids,sel[np.argsort(V[k,sel])[:60]])
            active[k]=np.vstack([evergreen,M[ids],prior[np.argsort(a)[:96]]])
        offsets=np.r_[0,np.cumsum(list(map(len,active)))].astype(np.int32)
        mat=np.ascontiguousarray(np.vstack(active))
        gf=np.zeros_like(P)
        mu=[.0015,.0006,.00025,.00012,.00005,.000022,.000009,.000004,.0000018][min(it,8)]
        out=ct.c_double()
        def fun(X):
            x=X*scales
            v=ev(base.ctypes.data,x.ctypes.data,gf.ctypes.data,mat.ctypes.data,offsets.ctypes.data,pair.ctypes.data,npair,mu,ct.byref(out))
            gf[782:805]-=2*np.pi
            return -v+2*np.pi*x[782:805].sum(), -gf*scales
        X,c,info=fmin_l_bfgs_b(fun,P/scales,maxiter=350 if it<3 else 520,m=16,bounds=box,factr=1e5)
        P=X*scales
        if verbose:print('iter',C.idx,it,round(-c,7),round(obj(P,C,nface=max(n,18)),7),info['nit'],round(time.monotonic()-st,2),flush=True)
        if path:np.save(path,P)
    print('final',C.idx,round(initial,7),round(obj(P,C,nface=31),7),round(time.monotonic()-st,2),flush=True)
    return P
if __name__=='__main__':
    for idx in map(int,sys.argv[2:]):one(Mesh(idx),int(sys.argv[1]),f's{idx}.npy',verbose=True)
