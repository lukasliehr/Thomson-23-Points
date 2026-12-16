"""Numerical sign and indexing checks for the optional coupled model."""
from solver import *
for idx in (744,486,600):
    C=Chart(idx)
    # Construct one test embedding. Only orientation and algebraic identities are tested.
    a=C.A;d=1/np.sqrt(a.sum(axis=1))
    w,V=np.linalg.eigh((a*d)*d[:,None])
    X=V[:,-4:-1];X/=np.linalg.norm(X,axis=1)[:,None]
    F=C.data['chart']['faces']
    if np.linalg.det(X[F[0]])<0:X[:,0]*=-1
    assert np.min(np.linalg.det(X[F]))>0
    D=X@X.T
    next0={}
    for i,j,k in F:
        next0[i,j]=k;next0[j,k]=i;next0[k,i]=j
    emax=0.;n=0
    for p,(m,l,r,h) in C.hinge.items():
        for g in C.perms:
            u,v,k,w=(g[x] for x in (m,l,r,h))
            t=D[u,v]
            orient=1 if next0[u,v]==k else -1
            L=frame(np.array([[t,D[v,k],D[u,k]]]),1,2,0,1)[0]
            R=frame(np.array([[t,D[v,w],D[u,w]]]),1,2,0,-1)[0]
            for i in [u,v]:
                b=np.array([np.sqrt((1+t)/2),(1 if i==u else -1)*np.sqrt((1-t)/2),0.])
                emax=max(emax,abs(D[k,w]-L@R),abs(D[i,k]*D[i,w]-(b@L)*(b@R)),abs(np.linalg.det(X[[i,k,w]])+orient*(b@np.cross(L,R))))
                n+=1
    assert emax<1.e-12
    print('sample',idx,'identities',3*n,'largest residual',emax)
