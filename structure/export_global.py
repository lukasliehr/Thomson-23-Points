"""Numerical proposal only. The independent recheck uses the resulting JSON."""
import sys,json
import numpy as np
from pathlib import Path
from numpy.polynomial.chebyshev import chebval,chebinterpolate
def export(path,name):
    d=np.load(path)
    N,K,cap=map(lambda k:d[k].item(),('N','K','top'))
    assert N==23 and K in (14,15,16) and d['st']==1 and cap==.816
    x=d['x']; unit=2**49
    enc=lambda v: np.rint(unit*np.asarray(v)).astype('int64').tolist()
    force=x[1:K+1]; off=K+1
    factors=[]
    for n in range(K+1,0,-1):
        a,b=np.tril_indices(n)
        M=np.empty((n,n))
        M[a,b]=M[b,a]=x[off:off+len(a)]/np.where(a==b,1.,np.sqrt(2.))
        off+=len(a)
        eig,U=np.linalg.eigh(M)
        factors.append(enc(U*np.sqrt(np.maximum(0,eig))))
    zonal=enc(np.sqrt(np.maximum(x[off:],0)))
    approx=[]
    for lo,hi in [(-1.,.4),(.4,cap)]:
        def t(y):return (lo+hi+(hi-lo)*y)/2
        def lam(y):return chebval((2*t(y)+1-cap)/(1+cap),force)
        h=chebinterpolate(lambda y:(1-(1+t(y))*lam(y))*(2-2*t(y))**(-.5), 2*K)
        q=chebinterpolate(lambda y:(2-2*t(y))**(-1.5), 2*K-1)
        approx.append(dict(h=enc(h),q=enc(q),ep=enc(1.e-10),er=enc(2.e-10)))
    obj=dict(n=N,K=K,scale=49,constant=enc(x[0]),force=enc(force),factors=factors,zonal=zonal,approx=approx)
    Path(name).write_text(json.dumps(obj,separators=(',',':'))+'\n')
if __name__=='__main__': export(*sys.argv[1:])
