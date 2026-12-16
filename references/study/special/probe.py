"""Numerical 3-point tests on S². All outputs are floating point, no interval verification."""
import sys, os, math, time, argparse, itertools
from pathlib import Path
import numpy as np
EBASE = Path(os.getenv('EXTRAP', str(Path.home()/'Extrapolation')))
sys.path[:0] = [str(EBASE / 'src'),str(EBASE / 'src/typed')]
from tp import TP,cheb,gegen_norm,Qk,triples_of
import ipm
from gentyped import basis

def options():
 a=argparse.ArgumentParser()
 a.add_argument('n',type=int)
 a.add_argument('K',type=int)
 a.add_argument('--t',type=float)
 a.add_argument('--caps',nargs='*',type=float)
 a.add_argument('--harm',type=int,default=3)
 a.add_argument('--cuts',type=str,default='ic')
 a.add_argument('--rounds',type=int,default=5)
 a.add_argument('--lp',type=int,default=27)
 a.add_argument('--ngrid',type=int)
 a.add_argument('--rand',type=int,default=30000)
 a.add_argument('--add',type=int,default=800)
 a.add_argument('--save')
 a.add_argument('--verb',action='store_true')
 a.add_argument('--solver',default='dense')
 a.add_argument('--case',default='')
 return a.parse_args()

def make_data(N):
 z=np.load(EBASE / f'runs/cand/cand_d3_s1_N{N}.npz')
 return z['Y'],float(z['E'])

class Probe(TP):
 def __init__(self,a):
  N,K=a.n,a.K
  self.a=a
  self.X,self.E=make_data(N)
  super().__init__(N,K,tmax=a.t or {17:.76,18:.76,24:.81}[N],lpdeg=a.lp)
  self.caps = np.array(a.caps if a.caps!=None else ({17:[.38],18:[.35,.51],24:[.35,.59]}[N]))
  self.nk = [K-k+1+(len(self.caps) if k<=a.harm else 0) for k in range(K+1)]
  self.blocks=[]
  self.off=[1+K+2]
  for n in self.nk:
   self.blocks.append((self.off[-1],n)); self.off.append(self.off[-1]+n*(n+1)//2)
  self.offlp=self.off[-1]
  self.conds=[]
  if 'i' in a.cuts:
   # choose every adjacent integer pair that straddles the mean candidate count, for single and double thresholds
   for b in itertools.product([-1,0,1],repeat=len(self.caps)):
    if not any(b) or next(v for v in b if v)!=1 or np.count_nonzero(b)>2: continue
    prod=(self.X@self.X.T)[:,:,None]
    cs=np.where(self.caps<0,prod<=self.caps,prod>=self.caps)
    d=(cs.sum(1)-(self.caps>=0))@b
    for m in sorted(set([math.floor(np.mean(d)+1e-8),math.ceil(np.mean(d)-1e-8)-1])):
      self.conds.append(('int',b,m))
  if 'c' in a.cuts:
   for idx,cap in enumerate(self.caps):
    if cap>=0:
     for c in [80,95,105,117,125,140,165,180]:
      for r in range(1,3):
       self.conds.append(('circ',idx,c,r))
  self.cases=[case for case in a.case.split(';') if case]
  self.nvar=self.offlp+self.lpdeg+len(self.conds)+len(self.cases)
  self.regidx=self.nvar
  self.names=[f'P{l}' for l in range(1,self.lpdeg+1)]+self.conds+self.cases
  print('model',a,'nvar',self.nvar,'target',self.E,'ceiling',self.tmax,'caps',self.caps,flush=True)
 def rows(self,p,show=False):
  N,K=self.N,self.K
  r=len(p)
  Y=np.asarray(p,dtype=float).T
  C=np.where(self.caps<0,Y[:,:,None]<=self.caps,Y[:,:,None]>=self.caps)
  F=(2-2*Y)**(-.5)
  Z=(Y+1)*(2/(self.tmax+1))-1
  A=np.empty((r,self.nvar),float)
  A[:,0]=-1
  b=F.sum(0)/(N-2)
  W=1-Y**2
  cr=np.roll(Y,1,axis=0)-Y*np.roll(Y,-1,axis=0)
  V=(2*W*F**3/(N-2)+cr*np.roll(F**3,-1,axis=0)+np.roll(cr*F**3,1,axis=0))
  A[:,1:self.off[0]]=np.einsum('iar,ar->ri',cheb(Z,K+1),V)
  Q=Qk(Y,np.roll(Y,-1,axis=0),np.roll(Y,1,axis=0),K,3)
  for k,n in enumerate(self.nk):
   B=basis(k,Y,K-k).transpose(1,2,0)
   if k<=self.a.harm: B=np.concatenate((B,C),axis=2)
   # endpoints of each oriented triple of distinct points plus diagonals, without the root itself
   D = Q[k,:,:,None]*np.roll(B,-1,axis=0) + W[:,:,None]**k/(N-2)*B
   M=np.einsum('ari,arj->rij',B,D)
   i,j,_=ipm._idx(n)
   A[:,self.off[k]:self.off[k+1]]=-(M[:,i,j]+M[:,j,i])*np.where(i==j,1,np.sqrt(2))
  A[:,self.offlp:self.offlp+self.lpdeg]=-(2*gegen_norm(Y,self.lpdeg,3)[1:].sum(1).T/(N-2)+N/self.ntri)
  if self.conds:
   ang=np.arccos(np.clip(cr/np.sqrt(np.maximum(1e-20,W*np.roll(W,-1,axis=0))),-1,1))/np.pi
  for i,t in enumerate(self.conds,start=self.offlp+self.lpdeg):
   if t[0]=='int':
    _,b0,m=t
    U=C@b0
    z=(U*np.roll(U,-1,axis=0)).sum(0)+(U*(U-2*m-1)).sum(0)/(N-2)+.5*m*(m+1)*N/self.ntri
   elif t[0]=='circ':
    _,idx,c,r0=t; c/=180.
    U=C[:,:,idx]
    z=(U*np.roll(U,-1,axis=0)*np.maximum(0,c-ang)).sum(0)-2*r0*c*U.sum(0)/(N-2)+r0*(r0+1)*N/self.ntri
   A[:,i]=-z
  for ci,cl in enumerate(self.cases):
   case,idx,x=cl.split(',')
   idx=int(idx); x=float(x); e=C[:,:,idx]
   m=e.sum(0)/(N-2)
   w=(e*np.roll(e,-1,axis=0)).sum(0)
   T=e.all(0).astype(float)
   d=(e.astype(int)-C[:,:,-1].astype(int))
   diff2=2*(d*np.roll(d,-1,axis=0)).sum(0)+2*(d*(d-6)).sum(0)/(N-2)+9*N/self.ntri
   z={'mle': x/self.ntri-m, 'mge':m-x/self.ntri,
      'd2ge':diff2-x/self.ntri,
      'Hge':T-2*m+(4*N-8-x)/self.ntri,
      'Hle':2*m-T+(x-4*N+8)/self.ntri,
      'nge':w-10*m+(15*N-x)/self.ntri,
      'bad5':2*w-18*m+(25*N-x)/self.ntri,
      'bad6':2*w-22*m+(36*N-x)/self.ntri,
      'Tge':T-x/self.ntri, 'Tle':x/self.ntri-T}[case]
   A[:,ci-len(self.cases)]=-z
  if show:
   assert all(v>=-1e-6 for v in -A[:,self.offlp:self.offlp+self.lpdeg+len(self.conds)].sum(0))
   print('force max',np.max(np.abs(A[:,1:self.off[0]].sum(0))), 'E',b.sum(),'linear',list(zip(self.names,np.round(-A[:,self.offlp:].sum(0),7).tolist())),flush=True)
   for o,n in self.blocks:
    e=np.linalg.eigvalsh(-ipm.smat(A[:,o:o+n*(n+1)//2].sum(0),n))
    assert e[0] > -1e-7,e
  return A,b

 def solve_test(self,P):
  A,b=self.rows(P); n=self.nvar
  c=np.zeros(n); c[0]=1
  if self.a.solver=='dense':
   sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'threepoint'))
   import dense
   x,z,it,gap,err,bd=dense.solve(A,b,self.nk,n-self.offlp,verbose=self.a.verb,tol=3e-10)
   return x, 'dense %.2g %.2g dg%.5g'%(err,gap,self.E-bd*self.ntri),it
  if self.a.solver=='ipm':
   m=n-self.offlp
   gs=[(np.arange(n),A,b),(np.arange(self.offlp,n),np.eye(m),np.zeros(m))]
   model=ipm.LMI(n,c,gs,self.blocks)
   x0=np.zeros(n)
   for o,k in self.blocks:
    x0[o:o+k*(k+1)//2]=ipm.svec(1e-5*np.eye(k))
   x0[self.offlp:]=1e-5
   x0[0]=float(np.min(A@x0+b))-.01
   sol=ipm.solve(model,x0=x0,mu0=.001,tol=2e-10,verbose=self.a.verb,mu_stop=1e-16,maxit=80)
   return sol['x'],sol['status'],sol['iters']
  raise ValueError('unknown solver')
 def eval(self,P,x):
  out=[]
  for j in range(0,len(P),5000):
   A,b=self.rows(P[j:j+5000]); out.append(A@x+b)
  return np.concatenate(out)
 def add_grid(self,rng,n):
  # force one side of the triangle to lie arbitrarily close to either side of each cap
  if len(self.caps)==0: return self.random(n,rng)
  p=self.random(n*4//5,rng)
  u=rng.choice(np.r_[self.caps-1e-9,self.caps+1e-9],n//5)
  v=rng.uniform(-1,self.tmax,n//5)
  t=u*v+np.cos(rng.uniform(0,np.pi,len(u)))*np.sqrt((1-u*u)*(1-v*v))
  p=np.concatenate([p,np.sort(np.array([u,v,t]).T)])
  return p[self.in_domain(p)]

 def test(self):
  a=self.a; rng=np.random.default_rng(433)
  tg=np.sort(triples_of(self.X),axis=1); self.rows(tg,show=True)
  grid=self.grid(a.ngrid or self.K+3,self.K+1)
  cand=np.unique(np.round(tg,11),axis=0)
  P=np.vstack((grid,cand,self.add_grid(rng,1500)))
  for it in range(a.rounds):
   start=time.perf_counter()
   x,st,ni=self.solve_test(P)
   t1=time.perf_counter()-start
   R=self.add_grid(rng,a.rand)
   v=self.eval(R,x)
   bad=np.argsort(v)[:a.add]; bad=bad[v[bad]<-1e-9]
   print(f'step {it} rows {len(P)} gap {self.E-x[0]*self.ntri:.9g} status {st} {ni} solve_s {t1:.2f} worst {v.min():.2g} add {len(bad)} total_s {time.perf_counter()-start:.2f}',flush=True)
   print('positive',[(nm,round(float(z),8)) for nm,z in zip(self.names[self.lpdeg:],x[self.offlp+self.lpdeg:]) if z>1e-7],flush=True)
   if a.save: np.savez(a.save,P=P,x=x)
   if not len(bad): break
   P=np.vstack((P,R[bad]))

if __name__=='__main__': Probe(options()).test()
