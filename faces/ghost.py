"""Numerical proposal search, no part of the proof."""
import numpy as np,sys,json,math,os,time
from numpy.polynomial.chebyshev import chebvander as Ch
from numpy.polynomial.legendre import legvander as Le
import dense
from scipy.optimize import minimize
class Model:
 def __init__(self,c,b=.818,K=10,H=10,L=18):
  self.c=c; self.b=b; self.K=K; self.H=H; self.L=L
  self.nk=list(range(K+1,0,-1))
  self.off=[1+H]
  for k in self.nk:self.off.append(self.off[-1]+k*(k+1)//2)
  self.n=self.off[-1]+L
  self.lo=np.arccos([c,c,b]); self.hi=np.full(3,np.pi)
 def grid(self,n):
  # All triples up to a region boundary and on each determinant facet
  ax=np.linspace(self.lo,self.hi,n).T
  ll=[np.stack(np.meshgrid(*ax),axis=-1).reshape(-1,3)]
  for i in [0,2]:
   for k in [-1,1]:
    u,v=np.meshgrid(ax[(i+1)%3],ax[(i+2)%3])
    t=np.abs(u-v) if k<0 else np.pi-np.abs(np.pi-u-v)
    ll.append(np.roll(np.c_[t.ravel(),u.ravel(),v.ravel()],i,axis=1))
  a=np.vstack(ll);u,v,t=a.T
  return np.unique(a[(u>=v-1e-10)&(u+v>=t-1e-10)&(t+v>=u-1e-10)&(t+u+v<=2*np.pi+1e-10)&(a>=self.lo-1e-10).all(1)].round(12),axis=0)
 def rows(self,a):
  u,v,t=np.cos(a).T
  R=1-u*u; S=1-v*v; q=[u*0+1,t-u*v]
  A=np.empty((len(a),self.n)); A[:,0]=-1
  f=(2-2*t)**(-.5)
  pp=lambda u: Ch((2*u+1-self.c)/(1+self.c),max(self.K,self.H))
  p,r=pp(u),pp(v)
  A[:,1:self.off[0]]=(f**3)[:,None]*((v-t*u)[:,None]*p[:,:self.H]+(u-t*v)[:,None]*r[:,:self.H])
  for k,n in enumerate(self.nk):
   if k>=2:q.append(2*q[1]*q[-1]-R*S*q[-2])
   i,j=np.tril_indices(n)
   A[:,self.off[k]:self.off[k+1]]=-np.where(i==j,1,np.sqrt(2))*((R**k/22)[:,None]*p[:,i]*p[:,j]+(S**k/22)[:,None]*r[:,i]*r[:,j]+q[k][:,None]*(p[:,i]*r[:,j]+p[:,j]*r[:,i]))
  if self.L:A[:,self.off[-1]:]=-2*Le(t,self.L)[:,1:]-1/11
  return A,f
 def matrices(self,x):
  mats=[]
  for k,n in enumerate(self.nk):
   i,j=np.tril_indices(n);M=np.zeros((n,n));M[i,j]=M[j,i]=x[self.off[k]:self.off[k+1]]/np.where(i==j,1,np.sqrt(2));mats.append(M)
  return mats
 def mine(self,x,V,z,remove=True):
  import ctypes as C
  lib=C.CDLL('./g.so')
  mats=self.matrices(x)
  par=np.concatenate([[self.c,self.b,self.K,self.H,self.L],x[:self.off[0]],x[self.off[-1]:]]+[M.ravel() for M in mats])
  rng=np.random.default_rng(42)
  a=np.vstack([self.grid(21),V[z>1e-9]])
  v=np.zeros(len(a))
  def f(a,v,j):lib.gtest(C.c_void_p(par.ctypes.data),C.c_void_p(a.ctypes.data),C.c_void_p(v.ctypes.data),len(v),j)
  f(a,v,0)
  t=np.unique(np.r_[np.argsort(v)[:550],np.arange(len(a)-(z>1e-9).sum(),len(a)),rng.integers(len(a),size=200)])
  a=np.ascontiguousarray(a[t]);v=v[t]; f(a,v,35)
  a[:,:2]=np.sort(a[:,:2])[:,::-1]
  p=np.argsort(v);_,ii=np.unique(a[p].round(5),axis=0,return_index=True);p=p[np.sort(ii)]
  a,v=a[p],v[p]
  A,b=self.rows(a)
  assert abs(A@x+b-v).max()<2e-8
  return a,v
def run(c,K,name,rounds,b=.818):
 m=Model(c,b,K,H=K+1,L=20); S=m.grid(K+7); S0=m.grid(8)
 start=time.time()
 print('job',m.n,c,b,K,name,flush=True)
 for it in range(rounds):
  A,bb=m.rows(S)
  x,z,j,gap,err,bd=dense.solve(A,bb,m.nk,m.L,tol=5.e-10,verbose=False)
  pts,v=m.mine(x,S,z)
  print(f'{it} {len(S)} j {j} gap={253*x[0]-203.93019067:+.8f} dual={253*bd-203.93019067:+.8f} corr={253*(x[0]+v.min())-203.93019067:+.8f} err={err:.1e} slack={v.min():.2e} time={time.time()-start:.1f}',flush=True)
  np.savez(name+'.npz',c=c,b=b,K=K,x=x,S=S,z=z)
  if v.min()>-5.e-9: break
  keep=z>max(z.max()*3.e-7,1e-10)
  if it<2: keep[:]=True
  S=np.unique(np.vstack([S0,S[keep],pts[v<min(.01*v.min(),-1e-10)]]).round(11),axis=0)
if __name__=='__main__':run(float(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]))
