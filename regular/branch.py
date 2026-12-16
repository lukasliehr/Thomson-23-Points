"""Numerical branch cells on one or several edge-product intervals."""
from opp import *
from scipy.ndimage import minimum_filter
def select(C,P):
    T,W,A=pts2(27);V=params2(P,C)@A.T
    gap=np.zeros((63,3));weights=np.zeros(63)
    for i in range(42):
        G=V[i]-V[i].min()
        for k,e in enumerate(C.edgeids[i]):
            t=T[:,k];a=np.min(G[t<.53]);b=np.min(G[t>.62]);c=np.min(G[(t>=.54)&(t<=.60)])
            gap[e]+=np.array([a,b,c])
    score=gap[:,2]-gap[:,:2].max(1)*4.0+np.abs(P[1561:].reshape(-1,3)[:,0])*.25
    return np.argsort(-score),gap
def cell(C,cuts):
    T=np.tile([.3122,.808],(63,1))
    for e,sg,t in cuts:
        T[e,sg]=t/1000.
    assert (T[:,1]>=T[:,0]).all()
    return T
def candidates(C,T,n,ow=2):
    X,w,M=pts2(n);om=[]
    for f in range(42):
        D=T[C.edgeids[f]]
        cuts=np.any(D!=[.3122,.808],axis=1)
        if not cuts.any():
            om.append(None);continue
        X0=X[((X>=D[:,0]-1.e-10)&(X<=D[:,1]+1.e-10)).all(1)]
        grid=[]
        for j in range(3):
            grid.append(np.linspace(*D[j],n))
        X1=np.stack(np.meshgrid(*grid,indexing='ij'),axis=-1).reshape(-1,3)
        x,y,z=X1.T;det=1+2*x*y*z-x*x-y*y-z*z
        X1=X1[(1-.81**2)*det>=2*.81**2*(1-x)*(1-y)*(1-z)-1.e-12]
        om.append(matrix2(np.vstack([X0,X1])))
    return om
def guess(C,P,T,n=28):
    M=params2(P,C);Z=pts2(n)[2]
    base=M@Z.T;X=candidates(C,T,n)
    bonus=0
    for f,H in enumerate(X):
        if H is not None:bonus+=(H@M[f]).min()-base[f].min()
    return bonus+obj2(P,C,nface=n)
def refine(C,P,T,steps=6,verbose=False):
    st=time.monotonic();ev=kernel2();base=base2(C)
    if len(P)==1561:P=np.r_[P,np.zeros(189)]
    fac=np.ones((34,23))
    fac[power[:-1]]=(.025/np.array([.55,.44,.329,.230,.139,.070]))[:,None]
    s=(.48,.65,.065,.6,.095)
    scales=np.r_[fac.ravel(),np.repeat(s[0],23),np.repeat(s[1],378),np.repeat(s[2],378),np.tile([s[3],s[3],s[4]],63)]
    def bounds(lo,hi,n):return [(lo,hi)]*n
    box=bounds(None,None,782)+bounds(-5/s[0],5/s[0],23)+bounds(0,2/s[1],378)+bounds(-1/s[2],1/s[2],378)+[(0,1.5/s[3]),(0,1.5/s[3]),(-1/s[4],1/s[4])]*63
    evergreen=[pts2(5)[2] if H is None else H for H in candidates(C,T,5)]
    active=evergreen.copy()
    for it in range(steps):
        npair=[64,80,88,96,112,128,160][min(it,6)]
        pair=pair2(C,npair)
        n=[14,16,19,23,26,29,33][min(it,6)]
        _,_,M=pts2(n);HZ=candidates(C,T,n)
        Y=params2(P,C)
        V=Y@M.T
        loc=V<=minimum_filter(V.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
        for k in range(42):
            prior=active[k]; a=prior@Y[k]
            if HZ[k] is None:
                ids=np.argsort(V[k])[:125]
                sel=np.flatnonzero(loc[k]);ids=np.union1d(ids,sel[np.argsort(V[k,sel])[:60]])
                chosen=M[ids]
            else:
                H=HZ[k];v=H@Y[k]
                chosen=H[np.argsort(v)[:280]]
            active[k]=np.vstack([evergreen[k],chosen,prior[np.argsort(a)[:96]]])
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
        X,c,info=fmin_l_bfgs_b(fun,P/scales,maxiter=560,m=20,bounds=box,factr=1e5)
        P=X*scales
        if verbose:print('step',it,round(-c,7),round(time.monotonic()-st,2),flush=True)
    return P
def work(idx,rank=0,steps=6):
    C=Mesh(idx);P=np.load(f'g{idx}.npy' if Path(f'g{idx}.npy').exists() else f'r1_{idx}.npy')
    order,gap=select(C,P);e=order[rank]
    print('choices',idx,order[:5],gap[order[:5]],flush=True)
    for sg in [1,0]:
        cuts=[(int(e),sg,566)];T=cell(C,cuts)
        out=refine(C,P,T,steps)
        print('branch',idx,cuts,guess(C,out,T),flush=True)
        np.savez(f'child{idx}_{e}_{sg}.npz',P=out,cuts=cuts)
if __name__=='__main__':
    for s in sys.argv[1:]:work(int(s))
