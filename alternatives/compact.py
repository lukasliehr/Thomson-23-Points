"""Small full-hull tests, dyadic witness generation by adaptive atom exchange."""
from solver import *
from scipy.optimize import minimize
from scipy.special import comb
from numpy.polynomial import polynomial as poly
def quantities(X):
    u,v,w=[np.roll(X,z,axis=-1) for z in range(3)]
    D=np.sqrt(1-u*u-v*v-w*w+2*u*v*w)
    J=(1+u-v-w)/D
    alpha=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
    return J,alpha
def qbasis(t,k,lo):
    x=(t-lo)/(B0-lo)
    return np.array([comb(k,j)*x**j*(1-x)**(k-j) for j in range(k+1)])
def solve2(C,lo,d=5,q=5,ell=6):
    st=time.monotonic();eq=Lin();ineq=Lin();pp=C.n;nv=len(C.verts);npair=C.off[pp]
    t=np.concatenate(C.atom)
    agg=sp.coo_matrix((np.ones(npair),(np.repeat(np.arange(pp),C.length[:pp]),np.arange(npair))),shape=(pp,npair)).tocsc()
    v=np.repeat(list(map(len,C.pairs)),C.length[:pp])
    obj=np.r_[v/np.sqrt(2-2*t),np.zeros(C.N-npair)]
    eq.row(np.ones(pp)); eq.add(np.repeat(np.arange(pp),C.length[:pp]),np.arange(npair),1.)
    ag=eq.row([2*np.pi*len(o) for o in C.verts])
    rp={p:ineq.row(np.zeros(q+1)) for p in C.hinge}
    for f,o in enumerate(C.faces):
        X=C.faceatom[f]; ids=C.ids[pp+f]; tri0=o[0];J,alpha=quantities(X)
        eq.add(eq.row([1.]),ids,1.)
        for k,r in enumerate(tri0):
            p=C.pid[tuple(j for j in tri0 if j!=r)]
            u=X[:,k]
            eq.add(ag+C.vid[r],ids,len(o)*alpha[:,k])
            row=eq.row(np.zeros(d))
            eq.block(row,ids,poly.polyvander((u-.64)/.17,d).T[1:])
            eq.block(row,C.ids[p],-poly.polyvander((C.atom[p]-.64)/.17,d).T[1:])
            if q>=0:ineq.block(rp[p],ids,-len(o)*J[:,k]*qbasis(u,q,lo))
    Aeq=eq.make(C.N);Aineq=ineq.make(C.N) if q>=0 else sp.csc_matrix((0,C.N))
    cons=[Aeq,Aineq,-sp.eye(C.N,format='csc')];rhs=[np.array(eq.rhs),np.array(ineq.rhs),np.zeros(C.N)]
    cones=[cl.ZeroConeT(Aeq.shape[0]),cl.NonnegativeConeT(Aineq.shape[0]),cl.NonnegativeConeT(C.N)]
    for h in range(1,ell+1):
        for V in C.Vs:
            m=V.shape[1]; jj,ii=np.tril_indices(m)
            R=(V.T@C.mat@V)[:,ii,jj].T*np.where(jj==ii,1.,np.sqrt(2.))[:,None]
            R[abs(R)<1e-8]=0
            rz=-sp.csc_matrix(R)@(agg@sp.diags(legvander(t,h)[:,h]))
            cons.append(sp.hstack([rz,sp.csc_matrix((len(ii),C.N-npair))],format='csc'));rhs.append((ii==jj).astype(float))
            cones.append(cl.PSDTriangleConeT(m))
    G=sp.vstack(cons,format='csc');H=np.concatenate(rhs)
    cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-8;cfg.tol_gap_rel=1.e-10;cfg.tol_feas=1.e-10
    res=cl.DefaultSolver(sp.csc_matrix((C.N,C.N)),obj,G,H,cones,cfg).solve()
    print('sample',C.idx,lo,G.shape,res.status,res.iterations,'margin',round(float(res.obj_val-U),9),'secs',round(time.monotonic()-st,2),flush=True)
    dual=np.asarray(res.z);lam=dual[ag:ag+nv]
    beta=dual[ag+nv:len(eq.rhs)].reshape(C.f,1+3*d)[:,1:].reshape(C.f,3,d)
    hb=np.maximum(0,dual[len(eq.rhs):len(eq.rhs)+len(ineq.rhs)]).reshape(len(rp),q+1)
    Q=np.zeros((C.n,q+1));Q[list(rp)]=hb
    Z=np.zeros((ell,N,N));s=len(eq.rhs)+len(ineq.rhs)+len(obj)
    for l in range(ell):
        for V in C.Vs:
            m=V.shape[1];H=np.zeros((m,m)); jj,ii=np.tril_indices(m)
            H[ii,jj]=dual[s:s+len(ii)]/np.where(jj==ii,2.,np.sqrt(2.)); s+=len(ii)
            Z[l]+=V@(H+H.T)@V.T
    assert s==len(dual)
    return dict(Z=Z,lam=lam,beta=beta,Q=Q,lo=lo)
def inspect(C,d,add,fine=False):
    Z=d['Z'];lam=d['lam'];beta=d['beta'];lo=d['lo'];Q=d['Q']
    cost=-np.trace(Z,axis1=1,axis2=2).sum()-2*np.pi*sum(len(o)*l for l,o in zip(lam,C.verts))
    minima=[];M=np.zeros((C.n,beta.shape[2]))
    for f,o in enumerate(C.faces):
        tri0=o[0];ps=[C.pid[tuple(j for j in tri0 if j!=r)] for r in tri0]
        np.add.at(M,ps,beta[f])
        L=lam[[C.vid[r] for r in tri0]]*len(o)
        def fun(X):
            J,a=quantities(X)
            v=a@L
            for j in range(3):
                x=X[...,j]; v+=poly.polyval((x-.64)/.17,np.r_[0,beta[f,j]])-J[...,j]*len(o)*np.tensordot(Q[ps[j]],qbasis(x,Q.shape[1]-1,lo),axes=1)
            return v
        xx=np.linspace(lo,B0,55 if fine else 23)
        grid=np.stack(np.meshgrid(xx,xx,xx,indexing='ij'),axis=-1)
        V=fun(grid)
        from scipy.ndimage import minimum_filter
        loc=V<=minimum_filter(V,3)
        inds=np.argsort(V[loc]);X=grid[loc][inds[:(60 if fine else 15)]]
        new=[]
        for x in X:
            y=minimize(fun,x,method='L-BFGS-B',bounds=[(lo,B0)]*3,options=dict(ftol=1.e-13,gtol=1.e-9))
            new.append(y.x)
        val=fun(np.array(new))
        minima.append(float(min(val)))
        if add:C.faceatom[f]=np.unique(np.vstack([C.faceatom[f],new]).round(11),axis=0)
    faces=minima;minima=[]
    for p,o in enumerate(C.pairs):
        u=np.linspace(*C.bound[p],40001 if fine else 8001);z=sum(Z[:,i,j] for i,j in o)
        y=len(o)/np.sqrt(2-2*u)-2*legvander(u,len(Z))[:,1:]@z-poly.polyval((u-.64)/.17,np.r_[0,M[p]])
        minima.append(float(min(y)))
        if add:
            xmin=u[y<=minimum_filter(y,3)]
            C.atom[p]=np.unique(np.r_[C.atom[p],xmin])
    C.update()
    bound=cost+sum(minima)+sum(faces)-203.930190663
    print('continuum guess',C.idx,lo,bound,flush=True)
    return bound,minima+faces
def run(idx,lo,ng,nn,it,out):
    C=Chart(idx);C.n=len(C.pairs);C.f=len(C.faces);m=C.A@C.A
    for p,o in enumerate(C.pairs):
        i,j=o[0];count=m[i,j]
        C.bound[p]=(lo,B0) if p in C.hinge else ((2*count*lo*lo/(1+(count-1)*B0)-1 if count else -1),[.338,.515,.53][count])
    C.atom=[np.linspace(l,h,ng if p in C.hinge else nn) for p,(l,h) in enumerate(C.bound)]
    x=np.linspace(lo,B0,ng)
    G=np.stack(np.meshgrid(x,x,x,indexing='ij'),axis=-1).reshape(-1,3)
    C.faceatom=[G]*C.f;C.update()
    best=-1e9
    for it0 in range(it):
        d=solve2(C,lo)
        b,m=inspect(C,d,True)
        if b>best:
            best=b
            dd=dict(index=idx,lo=str(lo),verts=C.verts,faces=C.faces,pairs=C.pairs,perms=C.perms)
            for k in ['Z','beta','lam','Q']:
                t=np.rint(d[k]*1e12).astype(np.int64)
                if k=='Z':
                    for z in t:
                        z[:]=(z+z.T)//2
                        z+=np.eye(N,dtype=np.int64)*int(max(50,50-1e12*np.linalg.eigvalsh(z/1e12).min()))
                dd[k]=t.tolist()
            dd['floors']=np.floor(np.array(m)*1e9).astype(np.int64).tolist()
            Path(out+'.json').write_text(json.dumps(dd,separators=(',',':'))+'\n')
        if it0==4 and b<-.015:break
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]),*map(int,sys.argv[3:6]),sys.argv[6])
