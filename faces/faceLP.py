"""Numerical sample for an additive bound per triangle of a spherical Delaunay mesh."""
import numpy as np
from itertools import combinations_with_replacement
from scipy.optimize import linprog
from numpy.polynomial.legendre import legvander as legs
import sys
import warnings
warnings.filterwarnings('ignore',message='Unrecognized options detected')
U=203.93019067
b=.816;c=.81
deg=np.arange(3,14)
def grid(n):
 # d >= c, triangle of chords on circumference with angular gaps 2A,2B,2C, A+B+C=pi
 g=[]
 for d in np.linspace(c,np.sqrt(1-2*(1-b)/3),n):
  r2=1-d*d
  l=np.arcsin(np.sqrt((1-b)/(2*r2)))
  a=np.linspace(l,np.pi/3,n)
  v1=(np.pi-3*a)[:,None]*np.linspace(0,.5,n)
  w=np.broadcast_to(a[:,None],v1.shape)
  z=v1+w
  A=np.stack([w,z,np.pi-w-z],axis=2).reshape(-1,3)
  g.append(1-2*r2*np.sin(A)**2)
 t=np.unique(np.vstack(g).round(11),axis=0)
 return t
def solve(phi,ne,scale,D=18,na=.547):
 p=grid(ne)
 u,v,w=[np.roll(p,i,axis=1) for i in range(3)]
 ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
 idx=D+1;N=idx+len(deg)+1
 f=(2-2*p)**(-.5)
 at=np.linspace(-1,na,2501)
 An=np.zeros((len(at),N));An[:,:idx]=legs(at,D);bn=(2-2*at)**(-.5)
 F=np.zeros((len(p),N));F[:,:idx]=.5*legs(p,D).sum(1); F[:,-1]=1.
 obj=np.zeros(N);obj[0]=-253;obj[1:idx]=11.5;obj[-1]=-42
 rng=np.random.default_rng(42)
 sl=np.empty((len(p),3,len(deg)))
 Sp=np.arange(len(p))[::max(len(p)//200,1)]
 T=np.column_stack([Sp,rng.integers(len(deg),size=(len(Sp),3))])
 for j in [0,1,2,3,len(deg)-1]:
  T=np.vstack([T,np.column_stack([Sp,np.full((len(Sp),3),j)])])
 for it in range(50):
  i=T[:,0]; Y=T[:,1:]
  At=F[i].copy()
  bt=.5*f[i].sum(1)-scale*(phi/deg)[Y].sum(1)
  for a in range(3):
   At[np.arange(len(i)),idx+Y[:,a]]-=ang[i,a]-2*np.pi/deg[Y[:,a]]
  sol=linprog(obj,A_ub=np.vstack([An,At]),b_ub=np.r_[bn,bt],bounds=[(None,None)]+[(0,None)]*D+[(-20,20)]*(N-idx),method='highs',options={'threads':1})
  if not sol.success:print(sol.message);return
  x=sol.x
  sl=(ang[:,:,None]-2*np.pi/deg)*x[idx:-1]-scale*phi/deg
  v=.5*f.sum(1)-F@x+sl.min(2).sum(1)
  worst=v.min()
  if worst>=-1.e-7:break
  q=np.argsort(v)[:min(200,(v<-1.e-8).sum())]
  T=np.vstack([T,np.column_stack([q,sl[q].argmin(2)])])
 print('s',scale,'base',-sol.fun,'limit',(U+sol.fun)/scale,'ang',np.round(sol.x[idx:-1],3),'slack',worst,flush=True)
if __name__=='__main__':
 for phi in [(deg-5)*(deg-6)/2,(deg==3).astype(float),(deg==4).astype(float),np.maximum(deg-6,0)]:
  print(phi,flush=True)
  for s in [.001,.003,.006,.01,.02,.04,.06,.10]:
   solve(phi,13,s)
