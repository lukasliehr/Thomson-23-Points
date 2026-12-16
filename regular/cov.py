"""Numerical proposal with one angular covariance matrix per star."""
from opp import *
from scipy.optimize import minimize
from scipy.ndimage import minimum_filter
def center(C,style):
    if not style:
        t=.68*np.ones(63)
        a=2*np.pi/C.d[C.F]
        return t,a
    A=C.A;z=1/np.sqrt(C.d);V=np.linalg.eigh((A*z)*z[:,None])[1][:,-4:-1]
    X=V/np.linalg.norm(V,axis=1)[:,None]
    def objective(y):
        Y=y.reshape(23,3);T=np.linalg.norm(Y,axis=1)
        X=Y/T[:,None];G=X@X.T
        s=G[I,J];w=np.maximum(.00001,2-2*s)**-.5;v=w**3
        val=w.sum()
        for ids,sg,lo,rate in [(C.E,-1,.54,4.),(C.R,1,.48,4.)]:
            delta=np.maximum(0,(s[ids]-lo)*sg)
            val+=rate*delta.dot(delta);v[ids]+=sg*2*rate*delta
        M=np.zeros_like(G);M[I,J]=M[J,I]=v
        h=M@X
        return val,((h-X*(X*h).sum(1)[:,None])/T[:,None]).ravel()
    x=minimize(objective,X.ravel(),jac=True,method='L-BFGS-B',options={'ftol':1.e-13}).x.reshape(23,3)
    x/=np.linalg.norm(x,axis=1)[:,None]
    t=np.clip((x@x.T)[I[C.E],J[C.E]],.35,.8)
    a=angleD(t[C.edgeids])[0]
    for i in range(23):
        sel=C.F==i;a[sel]+=(2*np.pi-a[sel].sum())/sel.sum()
    return t,a
def matrix3(X):
    m=matrix2(X)
    a=angleD(X)[0]-1.15;l=np.roll(X,-1,axis=-1)-.68;r=np.roll(X,-2,axis=-1)-.68
    v=-np.stack([a*a,l*l,r*r,2*l*r,2*a*l,2*a*r,a,l,r,np.ones_like(a)],axis=-1)
    return np.c_[m[:,0],np.concatenate([m[:,1:].reshape(-1,3,22),v],axis=2).reshape(len(X),-1)]
@lru_cache(2)
def pts3(n):
    x,w,_=pts(n)
    return x,w,matrix3(x)
def params3(P,C):
    m=params2(P[:1750],C)
    return np.c_[m[:,0],np.concatenate([m[:,1:].reshape(-1,3,22),P[1750:].reshape(-1,3,10)],axis=2).reshape(len(C.F),-1)]
def obj3(P,C,npair=256,nface=26):
    f,l,q,b=extract(P[:1561]);W=P[1561:1750].reshape(-1,3)
    vals=params3(P,C)@pts3(nface)[2].T
    t=np.linspace(*C.grid[C.R].T,npair).T
    z=zval(f)[C.R]
    ab=((2-2*t)**(-.5)-2*(legvander(t,6)[:,:,1:]*z[:,None,:]).sum(2))
    ids=np.searchsorted(C.R,C.opp)
    r=t[ids];a,b,c=W.T
    ab[ids]+=np.minimum(a[:,None]*(1.5-np.sqrt(2+2*r))+c[:,None],b[:,None]*(1.2-np.sqrt(2-2*r)))
    return -U-(f*f).sum()-2*np.pi*l.sum()+ab.min(axis=1).sum()+vals.min(axis=1).sum()
@lru_cache(None)
def kernel3():
    lib=ct.CDLL('./covfit.so')
    ev=lib.evaluate
    ev.argtypes=[ct.c_void_p]*6+[ct.c_int,ct.c_double,ct.c_void_p];ev.restype=ct.c_double
    return ev
def plan(C,t,a):
    h=a.ravel()-1.15
    ls=t[np.roll(C.edgeids,-1,axis=1)].ravel()-.68
    rs=t[np.roll(C.edgeids,-2,axis=1)].ravel()-.68
    L=np.zeros((126,10,6));L[:,:6,:]=np.eye(6)
    L[:,6,[0,4,5]]=-2*np.stack([h,ls,rs],axis=-1)
    L[:,7,[1,3,4]]=-2*np.stack([ls,rs,h],axis=-1)
    L[:,8,[2,3,5]]=-2*np.stack([rs,ls,h],axis=-1)
    L[:,9,:]=np.stack([h*h,ls*ls,rs*rs,2*ls*rs,2*h*ls,2*h*rs],axis=1)
    groups=[]
    for d in (5,6):
        inds=[];bases=[]
        w,V=np.linalg.eigh(np.eye(d)-np.ones((d,d))/d)
        Y=np.zeros((2*d,2*d-1));Y[:d,:d-1]=V[:,1:];Y[d:,d-1:]=np.eye(d)
        for i in np.flatnonzero(C.d==d):
            tags=np.flatnonzero(C.F.flatten()==i);inds.append(tags)
            edges=sorted({C.edgeids[f,j] for f,k in zip(tags//3,tags%3) for j in range(3) if j!=k})
            T=np.zeros((d,6,2*d-1,2*d-1))
            for j,tag in enumerate(tags):
                f,k=divmod(tag,3)
                U=Y[[j,d+edges.index(C.edgeids[f,(k+1)%3]),d+edges.index(C.edgeids[f,(k+2)%3])]]
                for z,(u,v) in enumerate([(0,0),(1,1),(2,2),(1,2),(0,1),(0,2)]):
                    T[j,z]=np.outer(U[u],U[v])
                    if u!=v:T[j,z]+=T[j,z].T
            bases.append(T.reshape(6*d,-1))
        groups.append((np.array(inds),np.array(bases),d))
    return L,groups
shift=np.array([1.,.5,.5,0.,0.,0.])
def project(P,groups,mu):
    out=P.copy()
    directions=[]
    for tags,B,d in groups:
        M=np.einsum('ij,ijk->ik',P[tags].reshape(len(tags),6*d),B).reshape(len(tags),2*d-1,2*d-1)
        w,V=np.linalg.eigh(M)
        if mu>0:
            s=np.exp((w[:,:1]-w)/mu);v=s.sum(axis=1)
            lo=w[:,0]-mu*np.log(v)
            D=(V*(s/v[:,None])[:,None,:])@V.transpose(0,2,1)
            J=np.einsum('ik,ijk->ij',D.reshape(len(tags),-1),B).reshape(len(tags),d,6)
            directions.append((tags,J))
        else:lo=w[:,0]-1.e-8
        out[tags]-=lo[:,None,None]*shift
    return out,directions
def run3(C,P,iters=7,path=None,sc=None,verbose=False,style=1):
    st=time.monotonic();ev=kernel3();base=base2(C)
    if len(P)==1561:P=np.r_[P,np.zeros(189)]
    if len(P)==1750:P=np.r_[P,np.zeros(756)]
    t,a=center(C,style)
    L,groups=plan(C,t,a)
    fac=np.ones((34,23))
    fac[power[:-1]]=(.025/np.array([.55,.44,.329,.230,.139,.070]))[:,None]
    s=[.5,.65,.065,.6,.095,.15] if sc is None else sc
    scales=np.r_[fac.ravel(),np.repeat(s[0],23),np.repeat(s[1],378),np.repeat(s[2],378),np.tile([s[3],s[3],s[4]],63),np.repeat(s[5],756)]
    def bounds(lo,hi,n):return [(lo,hi)]*n
    box=bounds(None,None,782)+bounds(-5/s[0],5/s[0],23)+bounds(0,2/s[1],378)+bounds(-1/s[2],1/s[2],378)+[(0,1.5/s[3]),(0,1.5/s[3]),(-1/s[4],1/s[4])]*63+bounds(None,None,756)
    evergreen=pts3(4)[2]
    active=[evergreen]*42
    def tocoef(P,mu):
        Z,dr=project(P[1750:].reshape(126,6),groups,mu)
        return np.r_[P[:1750],np.einsum('ijk,ik->ij',L,Z).ravel()],dr,Z
    for it in range(iters):
        npair=[64,80,88,96,112,128,160][min(it,6)]
        pair=pair2(C,npair)
        n=[14,16,19,23,26,29,33][min(it,6)]
        _,_,M=pts3(n)
        Y=params3(tocoef(P,0)[0],C)
        V=Y@M.T
        loc=V<=minimum_filter(V.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
        for k in range(42):
            prior=active[k]; a0=prior@Y[k]
            ids=np.argsort(V[k])[:125]
            sel=np.flatnonzero(loc[k]);ids=np.union1d(ids,sel[np.argsort(V[k,sel])[:60]])
            active[k]=np.vstack([evergreen,M[ids],prior[np.argsort(a0)[:96]]])
        offsets=np.r_[0,np.cumsum(list(map(len,active)))].astype(np.int32)
        mat=np.ascontiguousarray(np.vstack(active))
        gf=np.zeros(3010)
        mu=[.00028,.00013,.000055,.000026,.000010,.000004,.0000018][min(it,6)]
        out=ct.c_double()
        def fun(X):
            x,dr,z=tocoef(X*scales,mu*.5)
            v=ev(base.ctypes.data,x.ctypes.data,gf.ctypes.data,mat.ctypes.data,offsets.ctypes.data,pair.ctypes.data,npair,mu,ct.byref(out))
            gf[782:805]-=2*np.pi
            g=np.einsum('ijk,ij->ik',L,gf[1750:].reshape(126,10))
            for tags,J in dr:
                g[tags]-=J*(g[tags]*shift).sum(axis=(1,2))[:,None,None]
            return -v+2*np.pi*x[782:805].sum(), -np.r_[gf[:1750],g.ravel()]*scales
        X,c,info=fmin_l_bfgs_b(fun,P/scales,maxiter=530,m=20,bounds=box,factr=1e5)
        P=X*scales
        raw,dr,z=tocoef(P,0)
        if verbose:print('iter',C.idx,it,round(-c,7),round(obj3(raw,C,nface=max(n,18)),7),info['nit'],round(time.monotonic()-st,2),z.min(),z.max(),flush=True)
        if path:np.savez(path,P=P,raw=raw,t=t,a=a,z=z)
    print('final',C.idx,round(obj3(raw,C,nface=31),7),round(time.monotonic()-st,2),flush=True)
    return P
if __name__=='__main__':
    for idx in map(int,sys.argv[2:]):run3(Mesh(idx),np.load(f'g{idx}.npy' if Path(f'g{idx}.npy').exists() else f'r1_{idx}.npy'),int(sys.argv[1]),f'v{idx}.npz',verbose=True)
