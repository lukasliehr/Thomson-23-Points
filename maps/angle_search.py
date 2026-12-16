"""Generate a sampled dual with polynomial edge transfers for graph 744."""
from fans import *
import numpy.polynomial.polynomial as poly
def solve(ne,nn,q,ell=6):
    params=(.53,.53,.816,.53,.53); A=dict(graphs())[744]
    start=time.monotonic()
    obj,G,rhs,cones=setup(A,params,ne,nn,ell,1)
    orbits,B,blocks=orbit_data(A); perms=matching(A,A)
    def orbitize(X):
        X=set(X);Y=[]
        while X:
            x=min(X); y=sorted({tuple(sorted(p[i] for i in x)) for p in perms})
            X.difference_update(y);Y.append(y)
        return Y
    faces=orbitize((i,j,h) for i,j,h in combinations(range(N),3) if A[i,j] and A[i,h] and A[j,h])
    verts=orbitize((i,) for i in range(N))
    n=len(orbits);f=len(faces);nv=len(verts)
    U=np.linspace(-1,1,ne)
    H=np.array([U**i for i in range(q+1)])
    Q=sp.kron(sp.eye(3*f),sp.csc_matrix(H)).tocsc()
    rows=[i for i in range(Q.shape[0]) if i%(3*(q+1)) not in (q+1,2*(q+1))]
    old=cones[0].dim
    T=sp.block_diag([sp.eye(n),Q[rows],sp.eye(nv)],format='csc')
    G=sp.vstack([T@G[:old],G[old:]],format='csc')
    rhs=np.r_[T@rhs[:old],rhs[old:]]
    h=T.shape[0]
    cones[0]=cl.ZeroConeT(h)
    cfg=cl.DefaultSettings()
    cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-8;cfg.tol_gap_rel=1.e-10;cfg.tol_feas=1.e-10
    res=cl.DefaultSolver(sp.csc_matrix((len(obj),len(obj))),obj,G,rhs,cones,cfg).solve()
    print('sample',ne,nn,q,ell,G.shape,res.status,res.iterations,'margin',round(float(res.obj_val-203.930190663),8),'secs',round(time.monotonic()-start,2),flush=True)
    dual=np.asarray(res.z)
    beta=np.zeros(3*f*(q+1));beta[rows]=dual[n:h-nv];beta=beta.reshape(f,3,q+1)
    lam=dual[h-nv:h]
    coeff=np.zeros((ell,n));tr=0
    s=h+len(obj)
    for l in range(ell):
        for m,R,diag in blocks:
            b=dual[s:s+len(diag)]; s+=len(diag)
            coeff[l]+=R.T@b
            tr+=b@diag
    assert s==len(dual)
    # Symmetry-invariant Z from dual orbit coefficients. Off-diagonals determined by B. Diagonals via block maps.
    M=np.eye(N);g=M[np.array(perms[1])];h0=M[np.array(perms[2])]
    Vs=[]
    for a in [1,-1]:
        for b in [1,-1]:
            e,V=np.linalg.eigh((M+a*g)@(M+b*h0)/4)
            Vs.append(V[:,e>.5])
    s=h+len(obj)
    Z=np.zeros((ell,N,N))
    for l in range(ell):
        for V,(m,R,diag) in zip(Vs,blocks):
            H=np.zeros((m,m)); jj,ii=np.tril_indices(m)
            H[ii,jj]=dual[s:s+len(diag)]/np.where(jj==ii,2.,np.sqrt(2.)); s+=len(diag)
            Z[l]+=V@(H+H.T)@V.T
    assert np.max(np.abs(np.einsum('lij,pij->lp',Z,B)-coeff))<1e-8
    print('angles',lam,'beta abs max',abs(beta).max(),'eig min',np.linalg.eigvalsh(Z).min(),flush=True)
    return dict(params=params,Z=Z,beta=beta,lam=lam,faces=faces,verts=verts,orbits=orbits)
def save(d,path):
    scale=10**12
    Z=np.rint(d['Z']*scale).astype(np.int64)
    for z in Z:
        z[:]=(z+z.T)//2
        z+=np.eye(N,dtype=np.int64)*int(max(50,50-scale*np.linalg.eigvalsh(z/scale).min()))
    d['Z']=Z.tolist()
    for key in ['lam','beta']:d[key]=np.rint(d[key]*scale).astype(np.int64).tolist()
    Path(path+'.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
if __name__=='__main__':
    ne,nn,q=map(int,sys.argv[1:4])
    d=solve(ne,nn,q)
    save(d,sys.argv[4])
