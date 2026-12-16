"""Finite samples of exact two-face hinges. Match conditional moments against face and opposite marginals."""
from solver import *
from scipy.special import comb
def candidates(C):
    X=C.faceatom[0]
    P=frame(X,1,2,0,1)
    x,y,z=X.T
    D=np.sqrt(1-x*x-y*y-z*z+2*x*y*z)
    J=(1+x-y-z)/D
    ne=len(C.atom[next(iter(C.hinge))])
    edges=C.atom[next(iter(C.hinge))]
    res=[]
    for a in range(ne):
        ids=np.flatnonzero(C.xyz[:,0]==a)
        if not len(ids):continue
        L,R=np.meshgrid(ids,ids)
        L=L.ravel();R=R.ravel()
        w=(P[L]*P[R])@np.array([1.,1.,-1.])
        ok=(w<=.53)&(J[L]+J[R]>=-1e-12)
        # across t>=.515 requires four strong sides and s>.478.
        ok&=(w<=.515)|((x[L]>=.478)&(np.minimum(np.minimum(y[L],z[L]),np.minimum(y[R],z[R]))>=.53))
        res.append((L[ok],R[ok],w[ok]))
    L,R,w=[np.concatenate(v) for v in zip(*res)]
    return L,R,w
def moments(X,m):
    x,y,z=X.T
    F=frame(X,1,2,0,1)
    p,q,h=F.T
    if m==1:return np.array([np.ones(len(X)),p,h])
    if m==2:return np.array([np.ones(len(X)),p,q,h,p*p,p*q,q*q])
    if m==3:return np.array([np.ones(len(X)),p,q,h,p*p,p*q,q*q,h*p,h*q,(p-.74)**3,q**3])
    return np.array([np.ones(len(X)),p,q,h])
def attach(C,G,H,cones,obj,mode):
    m=mode%10;r=(mode//10)%10;typ=mode//100
    L,R,w=candidates(C)
    tot=len(w);nf=len(C.hinge);eq=Lin();offset=len(obj)
    X=C.faceatom[0];F=moments(X,m)
    n=F.shape[0]
    print('hinges per orbit',tot,'m',m,'r',r,'type',typ,flush=True)
    for count,(p,(i,j,k,l)) in enumerate(C.hinge.items()):
        s=C.atom[p];ne=len(s)
        ids=offset+np.arange(tot)+tot*count
        opp=C.pid[edge(k,l)]
        if r:
            row=eq.row(np.zeros(r))
            eq.block(row,C.ids[opp],chebvander((C.atom[opp]+.15)/.70,r).T[1:])
            eq.block(row,ids,-chebvander((w+.15)/.70,r).T[1:])
        for z,side in zip((k,l),(L,R)):
            f,a,b,c=C.face(i,j,z);cols=C.ids[C.n+f];X0=C.faceatom[f][:,[c,a,b]]
            if typ==0:
                row=eq.row(np.zeros(ne*n));P=moments(X0,m)
                rr=row+np.arange(n)[:,None]*ne
                eq.add(rr+C.xyz[:,c],cols,-P)
                eq.add(rr+C.xyz[side,0],ids,F[:,side])
            elif typ==1:
                xyz=C.xyz[:,[c,a,b]];nn=ne**3
                labels=np.ravel_multi_index(xyz.T,(ne,ne,ne))
                reverse=np.zeros(nn,int);reverse[labels]=np.arange(len(labels))
                row=eq.row(np.zeros(len(X0)))
                eq.add(row+np.arange(len(X0)),cols,-1.)
                eq.add(row+reverse[np.ravel_multi_index(C.xyz[side].T,(ne,ne,ne))],ids,1.)
            else:raise ValueError()
    aux=tot*nf
    eqmat=eq.make(offset+aux)
    G=sp.vstack([sp.hstack([G,sp.csc_matrix((len(H),aux))]),eqmat,sp.hstack([sp.csc_matrix((aux,offset)),-sp.eye(aux)])],format='csc')
    H=np.r_[H,eq.rhs,np.zeros(aux)]
    return G,H,cones+[cl.ZeroConeT(len(eq.rhs)),cl.NonnegativeConeT(aux)],np.r_[obj,np.zeros(aux)]
