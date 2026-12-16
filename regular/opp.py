"""Smooth conditional hinge and opposite-vertex transfers."""
from search import *
def correction(X):
    a,j=angleD(X)
    u,v,w=[np.roll(X,i,axis=-1) for i in range(3)]
    y=np.clip((.69-u)/.24,0.,1.);y=y*y*(3-2*y)
    p=(v+w)/np.sqrt(2+2*u)
    h=np.sqrt(1-u*u-v*v-w*w+2*u*v*w)/np.sqrt(1-u*u)
    return np.stack([y*(p-.75),(1-y)*(h-.60),-.5*y],axis=-1)
def matrix2(X):
    m=matrix(X)
    v=np.concatenate([m[:,1:].reshape(-1,3,19),correction(X)],axis=-1)
    return np.c_[m[:,0],v.reshape(len(X),-1)]
@lru_cache(2)
def pts2(n):
    x,w,_=pts(n);return x,w,matrix2(x)
def params2(P,C):
    m=params(P[:1561],C)
    v=np.concatenate([m[:,1:].reshape(-1,3,19),P[1561:].reshape(-1,3)[C.edgeids]],axis=-1)
    return np.c_[m[:,0],v.reshape(len(C.F),-1)]
def obj2(P,C,npair=256,nface=26):
    f,l,q,b=extract(P[:1561]);W=P[1561:].reshape(-1,3)
    M=params2(P,C)
    vals=M@pts2(nface)[2].T
    t=np.linspace(*C.grid[C.R].T,npair).T
    z=zval(f)[C.R]
    ab=((2-2*t)**(-.5)-2*(legvander(t,6)[:,:,1:]*z[:,None,:]).sum(2))
    ids=np.searchsorted(C.R,C.opp)
    r=t[ids];a,b,c=W.T
    ab[ids]+=np.minimum(a[:,None]*(1.5-np.sqrt(2+2*r))+c[:,None],b[:,None]*(1.2-np.sqrt(2-2*r)))
    return -U-(f*f).sum()-2*np.pi*l.sum()+ab.min(axis=1).sum()+vals.min(axis=1).sum()
@lru_cache(None)
def kernel2():
    lib=ct.CDLL('./opposite.so')
    ev=lib.evaluate
    ev.argtypes=[ct.c_void_p]*6+[ct.c_int,ct.c_double,ct.c_void_p];ev.restype=ct.c_double
    return ev
def base2(C):
    opp=np.full(190,-1,dtype=np.int32);opp[np.searchsorted(C.R,C.opp)]=np.arange(63)
    return np.ascontiguousarray(np.r_[np.c_[I,J].ravel(),C.F.ravel(),C.edgeids.ravel(),C.sign.ravel(),C.E,C.R,opp],dtype=np.int32)
def pair2(C,npair):
    t=np.linspace(*C.grid[C.R].T,npair).T
    pair=np.zeros((190,2,npair,10))
    pair0=-2*legvander(t,6);pair0[:,:,0]=1/np.sqrt(2-2*t)
    pair[:,:,:,:7]=pair0[:,None,:,:]
    pair[:,0,:,7]=1.5-np.sqrt(2+2*t)
    pair[:,1,:,8]=1.2-np.sqrt(2-2*t)
    pair[:,0,:,9]=1.
    opp=np.full(190,-1,dtype=np.int32);opp[np.searchsorted(C.R,C.opp)]=np.arange(63)
    pair[opp<0,:,:,7:]=0
    return pair
def run(C,P,iters=7,path=None,sc=None,verbose=False):
    st=time.monotonic();ev=kernel2();base=base2(C)
    if len(P)==1561:P=np.r_[P,np.zeros(189)]
    fac=np.ones((34,23))
    fac[power[:-1]]=(.025/np.array([.55,.44,.329,.230,.139,.070]))[:,None]
    s=[.032,.08,.019,.15,.035] if sc is None else sc
    scales=np.r_[fac.ravel(),np.repeat(s[0],23),np.repeat(s[1],378),np.repeat(s[2],378),np.tile([s[3],s[3],s[4]],63)]
    def bounds(lo,hi,n):return [(lo,hi)]*n
    box=bounds(None,None,782)+bounds(-5/s[0],5/s[0],23)+bounds(0,2/s[1],378)+bounds(-1/s[2],1/s[2],378)+[(0,1.5/s[3]),(0,1.5/s[3]),(-1/s[4],1/s[4])]*63
    evergreen=pts2(5)[2]
    active=[evergreen]*42
    for it in range(iters):
        npair=[64,80,88,96,112,128,160][min(it,6)]
        pair=pair2(C,npair)
        n=[14,16,19,23,26,29,33][min(it,6)]
        _,_,M=pts2(n)
        Y=params2(P,C)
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
        mu=[.00028,.00013,.000055,.000026,.000010,.000004,.0000018][min(it,6)]
        out=ct.c_double()
        def fun(X):
            x=X*scales
            v=ev(base.ctypes.data,x.ctypes.data,gf.ctypes.data,mat.ctypes.data,offsets.ctypes.data,pair.ctypes.data,npair,mu,ct.byref(out))
            gf[782:805]-=2*np.pi
            return -v+2*np.pi*x[782:805].sum(), -gf*scales
        X,c,info=fmin_l_bfgs_b(fun,P/scales,maxiter=600,m=20,bounds=box,factr=1e5)
        P=X*scales
        if verbose:print('iter',C.idx,it,round(-c,7),round(obj2(P,C,nface=max(n,18)),7),info['nit'],round(time.monotonic()-st,2),flush=True)
        if path:np.save(path,P)
    print('final',C.idx,round(obj2(P,C,nface=31),7),round(time.monotonic()-st,2),flush=True)
    return P
if __name__=='__main__':
    for idx in map(int,sys.argv[2:]):run(Mesh(idx),np.load(f's{idx}.npy'),int(sys.argv[1]),f'o{idx}.npy',verbose=True)
