from metricbase import *
from tree import sequence
from metriccheck import verify_cov
def decode(x):
    p=x[-1008:]
    base,(_,L,h,W)=shifted(p)
    hh=2*h.transpose(0,2,1)@W@h
    form=base[:,6:12]-hh[:,q1,q2]
    form[:,:3]+=5.e-6
    scaled=np.r_[np.rint(center*2**28),np.rint(form.ravel()*2**28),np.rint(h.ravel()*2**26),np.rint(W[:,q1,q2].ravel()*2**28)]
    assert np.abs(scaled).max()<2**31
    return base,scaled.astype('<i4')
def classify(c,x,force=True,n=37):
    fix,coeff=decode(x);s=c.s;lim=c.lim
    y=expand(x[:-1008])
    r0,goal,M,vv,cost=c.sample(y,n)
    V0=lim[s.D,0][:,None,:]+sub(n)[None,:,:]*np.diff(lim,axis=1)[s.D,0][:,None,:]
    delta=-vv.min(1)
    vv+=np.einsum('ijk,ik->ij',features2(V0),fix)
    delta+=vv.min(1)
    raw=r0+delta.sum();goal+=delta
    arr=np.r_[y[:3312]*2**25,y[3312:]*2**28,goal*2**28]
    assert abs(arr).max()<2**31
    w=np.rint(arr).astype('<i4')
    ret=verify_cov(c.X,w,coeff) if raw>0 or force else (0,np.zeros(5))
    return raw,w,coeff,ret
