"""Generate numerical competitor minima, deduplicating by energy. No claims of completeness."""
import os
for v in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','RAYON_NUM_THREADS'):
    os.environ[v]='1'
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import sys

def unit(x):
    return x / np.linalg.norm(x,axis=1)[:,None]

def objective(y):
    z=y.reshape((-1,3))
    x=unit(z)
    d2=2-2*x@x.T
    np.fill_diagonal(d2,np.inf)
    inv = np.maximum(1e-28,d2)**-.5
    e=inv.sum()/2
    g=(inv**3)@x
    g=(g-x*(g*x).sum(axis=1)[:,None])/np.linalg.norm(z,axis=1)[:,None]
    return e,g.ravel()

def findmin(x0):
    opt=minimize(objective,unit(x0).ravel(),method='L-BFGS-B',jac=True,options=dict(ftol=5.e-16,gtol=1.e-9,maxiter=600,maxcor=20))
    x=unit(opt.x.reshape((-1,3)))
    e,g=objective(x.ravel())
    return x,e,np.linalg.norm(g)

def run(n, trials):
    rng=np.random.default_rng(20261215+n)
    records={}
    for it in range(trials):
        x0=rng.normal(size=(n,3))
        x,e,err=findmin(x0)
        if err>1e-5:
            continue
        key=round(float(e),8)
        prev,count=records.get(key,(None,0))
        if prev is None or prev[0]>err:
            prev=(err,e,x)
        records[key]=(prev,count+1)
    dst=Path(f'min{n}')
    dst.mkdir(exist_ok=True)
    for k,(key,((err,e,x),count)) in enumerate(sorted(records.items())):
        np.savetxt(dst/f'{k}.txt',x)
        print(n,k,f'{e:.14f}', count, f'{err:.3g}', np.unique(np.round((x@x.T)[np.triu_indices(n,1)],5)).tolist() if k==0 else '',flush=True)
if __name__=='__main__':
    run(int(sys.argv[1]), int(sys.argv[2]))
