"""Floating search by sampling, adaptive cuts and local minimization."""
from model import ROOTS
import time
import numpy as np
def optimize(m,t,x,P,it=7):
 # coordinate descent + Gram boundary slides, unrolled line search
 lo,hi=np.array([m.box[p] for p in t]).T
 q=m.slacks(t,P,x)
 d=max(hi-lo)/22
 for r in range(it):
  B=[P]
  for i in range(3):
   u,v,w=np.roll(P,-i,axis=1).T
   for sign in (-1,1):
    y=np.clip(v+sign*d,lo[(i+1)%3],hi[(i+1)%3])
    z=w
    D=np.sqrt(np.maximum(0,(1-y*y)*(1-z*z)))
    h=np.minimum(np.maximum(u,y*z-D),y*z+D)
    B.append(np.roll(np.stack([h,y,z],axis=1),i,axis=1))
    # include endpoint from either side
    B.append(np.roll(np.stack([y*z+sign*D,y,z],axis=1),i,axis=1))
  Q=np.vstack(B); ix=np.all((Q>=lo-1e-12)&(Q<=hi+1e-12),axis=1)
  V=np.full(len(Q),100.)
  V[ix]=m.slacks(t,Q[ix],x)
  V=V.reshape(len(B),len(P))
  ii=V.argmin(axis=0)*len(P)+np.arange(len(P))
  P=Q[ii,:]; q=V.min(axis=0)
  d*=.58
 return P,q

def iterate(m,path,steps):
 print(m.box, m.nvar,m.c,m.lam,flush=True)
 g=13
 cap=700 if m.n==17 else 960
 D={t:m.grid(t,g) for t in ROOTS}
 Explore={t:m.grid(t,25) for t in ROOTS}
 best=-1e9
 for it in range(steps):
  print(it, {t:len(v) for t,v in D.items()},flush=True)
  x,z=m.solve(D,1e-5,x if it>=1 and m.M>=5 else None)
  if -x@m.q < m.target-.015: break
  P={}; corr=0.; start=0;tt=time.time()
  for t,X in D.items():
   u=z[start:start+len(X)]; start+=len(X)
   U=Explore[t]; v=m.slacks(t,U,x)
   k,idx=np.unique(np.round(U/.09),axis=0,return_inverse=True)
   vv=np.minimum.at
   vm=np.full(len(k),np.inf)
   vv(vm,idx,v)
   ix=np.where(v<=vm[idx]+1e-12)[0]
   ix=ix[np.argsort(v[ix])[:110]]
   # optimize near worst points on each region and active support
   new,w=optimize(m,t,x,np.vstack([U[ix],X[np.argsort(-u)[:60]]]),7)
   imin=w.argmin()
   print(t,round(w[imin]*m.cnt[t],7), new[imin].round(5),flush=True)
   corr+=min(0,w[imin])*m.cnt[t]
   mn=m.slacks(t,X,x)
   keep=(u>1e-5)|(mn<max(1e-5,0.008/m.cnt[t]))
   keep[np.argsort(mn)[:50]]=True
   P[t]=np.unique(np.vstack([X[keep],X[:1],new[np.argsort(w)[:70]],U[ix[:12]],m.grid(t,5) if t=="SSD" else m.grid(t,6) if t=="DXX" and m.n==18 else m.grid(t,3,False)]).round(12),axis=0)
   if len(P[t])>cap:
    P[t]=P[t][np.argsort(m.slacks(t,P[t],x))[:cap]]
   P[t]=np.unique(np.vstack([P[t],m.grid(t,6)]).round(12),axis=0)
  val=-x@m.q-m.target+corr
  print('Estimate Δ=',val,'inspect',time.time()-tt,flush=True)
  D=P
  if val>best or it==2:
   best=val
   np.savez(path,x=x)
  if val>.004 and val>0.85*(-x@m.q-m.target):break
