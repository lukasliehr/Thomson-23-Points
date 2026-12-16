"""Look for a finite collection of rational distance distributions defeating labelled PSD bounds."""
from probe import *
from census import matching
from numpy.polynomial.legendre import legvander
import clarabel as cl
import scipy.sparse as sp, json,math

def orbit_data(A):
    perms=matching(A,A)
    assert len(perms) in (1,2,4,6)
    M=np.eye(N)
    g=M[np.array(perms[1])] if len(perms)>1 else M;h=M[np.array(perms[2])] if len(perms)>2 else M
    if len(perms)==6:
        # Project onto the fixed space for the cyclic subgroup C3, then split by a reflection.
        P=[M[np.array(p)] for p in perms[1:]]
        h=next(x for x in P if np.array_equal(x.T,x))
        r=next(x for x in P if not np.array_equal(x.T,x))
        g=(2.*(M+r+r.T)/3.)-M
    assert np.array_equal(g.T,g) and np.array_equal(h.T,h) and np.allclose(g@h,h@g)
    Vs=[]
    for s in [1,-1]:
        for t in [1,-1]:
            e,V=np.linalg.eigh((M+s*g)@(M+t*h)/4)
            if np.any(e>.5):Vs.append(V[:,e>.5])
    avail=set(zip(I.tolist(),J.tolist()))
    orbits=[]
    while avail:
        i,j=min(avail)
        a=sorted({tuple(sorted((p[i],p[j]))) for p in perms})
        avail.difference_update(a)
        orbits.append(a)
    k=len(orbits)
    B=np.zeros((k,N,N))
    for p,o in enumerate(orbits):
        for i,j in o:B[p,i,j]=B[p,j,i]=1
    assert np.max(np.abs(B.sum(axis=0)+M-1))<1e-14
    blocks=[]
    for V in Vs:
        m=V.shape[1]; jj,ii=np.tril_indices(m)
        R=(V.T@B@V)[:,ii,jj].T*np.where(jj==ii,1.,np.sqrt(2.))[:,None]
        R[abs(R)<1e-8]=0
        blocks.append((m,R,(ii==jj).astype(float)))
    for i,V in enumerate(Vs):
        for W0 in Vs[:i]:
            assert np.max(abs(W0.T@B@V))<1e-8
    return orbits,B,blocks

def grid(A,orbits,params,scale=1000,count=25,cap=1997):
    types=table_types(*params);B=A@A
    chord=[];atoms=[];weight=[]
    for p,o in enumerate(orbits):
        i,j=o[0];lo,hi=types[5 if A[i,j] else min(B[i,j],4)]
        low=math.isqrt(int((2-2*hi)*scale**2))+1
        high=min(cap,math.isqrt(int((2-2*lo)*scale**2))-1)
        s=np.unique(np.rint(np.linspace(low,high,count)).astype(np.int64))
        weight.extend([len(o)]*len(s));atoms.extend([p]*len(s));chord.extend(s.tolist())
    return np.array(atoms),np.array(chord),np.array(weight)

def search(params,key='trial',ell=8,count=25,eps=1e-6,idx=744,cap=1997):
    A=dict(graphs())[idx]
    orbits,B,blocks=orbit_data(A)
    atoms,chord,weight=grid(A,orbits,params,count=count,cap=cap)
    num=len(atoms);k=len(orbits)
    T=1-.5*(chord/1000.)**2
    P=legvander(T,1200).T
    agg=sp.coo_matrix((np.ones(num),(atoms,np.arange(num))),shape=(k,num)).tocsc()
    obj=1000*weight/chord
    cfg=cl.DefaultSettings()
    cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-8;cfg.tol_gap_rel=1.e-9;cfg.tol_feas=1.e-9
    degs=list(range(1,ell+1))
    start=time.monotonic()
    for it in range(10):
        constraints=[agg,-sp.eye(num,format='csc')]
        rhs=[np.ones(k),np.zeros(num)]
        cones=[cl.ZeroConeT(k),cl.NonnegativeConeT(num)]
        for d in degs:
            F=agg@sp.diags(P[d])
            for m,R,diag in blocks:
                constraints.append(-sp.csc_matrix(R)@F);rhs.append(diag*(1-eps))
                cones.append(cl.PSDTriangleConeT(m))
        G=sp.vstack(constraints,format='csc')
        res=cl.DefaultSolver(sp.csc_matrix((num,num)),obj,G,np.concatenate(rhs),cones,cfg).solve()
        prob=np.maximum(0,np.array(res.x))
        prob/=np.maximum(1e-15,agg@prob)[atoms]
        Y=np.eye(N)[None,:,:]+np.einsum('op,pij->oij',(P*prob)@agg.T,B)
        mineig=np.linalg.eigvalsh(Y[1:])[:,0]
        bad=sorted((z,d+1) for d,z in enumerate(mineig) if z<eps*.1)
        print('sample',key,params,'ell',degs,'status',res.status,'iter',res.iterations,'margin',round(float(obj@prob-U),9),'bad',len(bad),'worst',[(round(float(z),6),d) for z,d in bad[:8]],'elapsed',round(time.monotonic()-start,2),flush=True)
        if obj@prob>float(U):break
        total=10**11
        rounded=np.rint(prob*total).astype(np.int64)
        rows=[]
        for p,o in enumerate(orbits):
            sel=np.flatnonzero(atoms==p)
            rounded[sel[prob[sel].argmax()]]+=total-rounded[sel].sum()
            rows.append([o,[[int(chord[j]),int(rounded[j])] for j in sel if rounded[j]>0]])
        data={'index':idx,'graph':open('min5.g6').read().splitlines()[idx],'params':[str(x) for x in params],'degrees':degs,'rows':rows}
        Path(key+'.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
        if not bad:break
        degs.extend(d for z,d in bad if d not in degs)
if __name__=='__main__':
    search((.53,.53,.816,.53,.53),'wide')
    search((.49,.49,.82,.1,.35),'mid')
