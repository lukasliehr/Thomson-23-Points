"""Exploratory graph-specific Legendre bounds, numerical only.
Collocation model adapted from N16 Certificates/Reference/smaller/zonal/search.py,
commit 094168ed9815742b62607a49b38f8a9c9fc9f3be. Extra extrema via exchange.
"""
import os
for v in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','RAYON_NUM_THREADS'):
    os.environ[v]='1'
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import legvander
from numpy.polynomial import Polynomial
import scipy.sparse as sp
import clarabel as cl
import multiprocessing as mp
import time,sys
PARAMS={16:(.3,.717,-.15),17:(.35,.734,-.10),18:(.39,.744,-.04)}
def data(n, run=0):
    x=np.loadtxt(f'min{n}/{run}.txt')
    u=np.triu_indices(n,1)
    g=(x@x.T)[u]
    energy=((2-2*g)**-.5).sum()
    return x,g,u,energy

def domain(a,u,t,b,gap=None):
    m=(a@a)[u]
    edge=a[u]>0
    lo=np.where(edge,t,np.where(m>0,2*m*t*t/(1+(m-1)*b)-1,-1))
    hi=np.where(edge,b,t)
    if gap is not None and gap<t:
        hi[(~edge)&(m==0)]=gap
        lo[edge&(m==0)]=max(t,{(17,.37):.5,(18,.37):.56,(17,.39):.47,(17,.4):.45,(18,.35):.58}.get((len(a),t),{16:.5,17:.53,18:.55}[len(a)]))
    return np.c_[lo,hi]
def graph(n,t,b,gap,edit,delta=None):
    x,g,u,U=data(n)
    if edit=='other':
        x,g,u,_=data(n,1)
    a=(x@x.T>=t).astype(np.int32)-np.eye(n,dtype=np.int32)
    if edit not in ('base','other'):
        idx=np.argmin(abs(g-float(edit)))
        i,j=u[0][idx],u[1][idx]
        a[i,j]=a[j,i]=1-a[i,j]
    bounds=domain(a,u,t,b,gap)
    if delta is not None:
        bounds=np.c_[np.maximum(bounds[:,0],g-delta),np.minimum(bounds[:,1],g+delta)]
        assert (bounds[:,1]>=bounds[:,0]).all()
    return a,bounds,g,u,U

def solve(n,u,d,grid,g,penalty):
    I,J=u
    p=len(I)
    k=n*(n+1)//2
    packed=J*(J+1)//2+I
    diag=np.arange(n)*(np.arange(n)+3)//2
    idx=np.repeat(np.arange(p),[len(r) for r in grid])
    t=np.concatenate(grid)
    B=legvander(t,d)[:,1:]
    rows=len(t); cols=p+k*d
    M=sp.coo_matrix((
         np.r_[-np.ones(rows),np.sqrt(2)*B.ravel()],
         (np.r_[np.arange(rows),np.repeat(np.arange(rows),d)],
          np.r_[idx,(p+packed[idx][:,None]+k*np.arange(d)).ravel()])),
         shape=(rows,cols))
    A=sp.vstack((M,-sp.eye(cols,format='csr')[p:]),format='csc')
    b=np.r_[(2-2*t)**-.5-penalty*(t-g[idx])**2,np.zeros(k*d)]
    c=np.r_[np.ones(p),np.zeros(k*d)]
    c[(p+diag[:,None]+k*np.arange(d)).ravel()]=1
    cones=[cl.NonnegativeConeT(rows)]+[cl.PSDTriangleConeT(n) for _ in range(d)]
    cfg=cl.DefaultSettings()
    cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-8;cfg.tol_gap_rel=1.e-10;cfg.tol_feas=1.e-9
    res=cl.DefaultSolver(sp.csc_matrix((cols,cols)),c,A,b,cones,cfg).solve()
    raw=np.array(res.x[p:]).reshape(d,k)
    Z=np.zeros((d,n,n))
    Z[:,I,J]=raw[:,packed]/np.sqrt(2)
    Z+=Z.transpose(0,2,1)
    Z[:,np.arange(n),np.arange(n)]=raw[:,diag]
    w,q=np.linalg.eigh(Z)
    F=q*np.sqrt(np.maximum(w,0))[:,None,:]
    return -res.obj_val,F,str(res.status)

def extremal(F,u,bounds,g,penalty):
    z=(F@F.transpose(0,2,1))[:,u[0],u[1]].T
    # r^2 d/dr of the pair function is a polynomial in r.
    d=F.shape[0]
    t=Polynomial([1.,0.,-.5])
    P=[Polynomial([1]),t]
    for j in range(1,d):
        P.append(((2*j+1)*t*P[j]-j*P[j-1])/(j+1))
    V=np.array([np.pad(q.deriv().coef,(2,2*d-len(q.deriv().coef))) for q in P[1:]])
    H=-2*z@V
    H[:,0]=-1
    H[:,3]+=2*penalty*(1-g)
    H[:,5]-=penalty
    extra=[]; mins=[]
    for h,(lo,hi),z0,g0 in zip(H,bounds,z,g):
        roots=np.polynomial.polynomial.polyroots(h)
        r=roots.real[(np.abs(roots.imag)<1e-7)&(roots.real>0)]
        a=1-r*r/2
        a=np.r_[lo,hi,a[(a>lo)&(a<hi)]]
        val=(2-2*a)**-.5-penalty*(a-g0)**2-2*legvander(a,d)[:,1:]@z0
        mins.append(val.min())
        extra.append(a[val<=val.min()+.001])
    return np.sum(mins)-(F**2).sum(),extra

def one(args):
    n,t,b,gap,edit,delta,penalty,d,samples,reps=args
    start=time.monotonic()
    a,bounds,g,u,U=graph(n,t,b,gap,edit,delta)
    grid=list(np.linspace(*bounds.T,samples).T)
    if delta is not None:
        grid=[np.r_[row,x] for row,x in zip(grid,g)]
    best=-np.inf
    for it in range(reps):
        upper,F,status=solve(n,u,d,grid,g,penalty)
        lower,extra=extremal(F,u,bounds,g,penalty)
        if lower>best:
            best=lower
            ff=F
        if upper-best<2.e-6:
            break
        grid=[np.unique(np.r_[r,e]) for r,e in zip(grid,extra)]
    fmt=lambda x: '-' if x is None else str(x)
    suffix='_'.join(map(fmt,args[:8]))
    Path('factors').mkdir(exist_ok=True)
    np.save(f'factors/{suffix}.npy',ff)
    return ' '.join(map(fmt,args[:8]))+f' {samples} {it+1} {a.sum()//2} {best-U:.9f} {upper-U:.9f} {status} {time.monotonic()-start:.3f}'
def run(jobs,workers):
    print('n theta b gap edit delta penalty degree samples rounds edges continuum_minus_E sampled_minus_E status secs',flush=True)
    with mp.Pool(workers) as pool:
        for msg in pool.imap_unordered(one,jobs):
            print(msg,flush=True)
if __name__=='__main__':
    jobs=[]
    for n,edits in [(16,['other',.47254,'base']),(17,[.30902,.25688,.56576,'base']),(18,[.45582,.20341,'base'])]:
        for edit in edits:
            jobs.append((n,*PARAMS[n],edit,None,0,5,21,int(sys.argv[2])))
    run(jobs,int(sys.argv[1]))
