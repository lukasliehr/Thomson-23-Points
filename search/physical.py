"""Numerical proposal samples near the boundary of the necessary cap condition."""
import numpy as np,os
def slack(Q):
 d2=1.-(Q*Q).sum(-1)+2.*Q.prod(-1)
 return .3439*d2-1.3122*(1.-Q).prod(-1)
def cap(Q):
 if os.getenv('MASK','0')!='1':return Q
 g=slack(Q)
 bad=g<0.
 if not bad.any():return Q
 centers=Q[np.arange(42),g.argmax(1)]
 i,j=np.nonzero(bad)
 a=Q[i,j].copy();b=centers[i].copy()
 for _ in range(13):
   m=.5*(a+b)
   ok=(slack(m)>=0.)[:,None]
   a=np.where(ok,a,m);b=np.where(ok,m,b)
 Q[i,j]=b
 return Q
