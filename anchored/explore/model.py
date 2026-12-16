"""Numerical search for stationary exclusion of a crossing pair on S². No witness is accepted without running verify.py."""
import numpy as np, scipy.sparse as sp, clarabel, time, sys, json, math
from numpy.polynomial.legendre import legvander as legs
from numpy.polynomial.chebyshev import chebvander as chebs
from math import comb
TYPES = {"S": "AA", "D": "AA", "X": "AB", "Y": "BB"}
ROOTS = {"SSD": "AAA", "SXX": "ABA", "DXX": "ABA", "XXY": "ABB", "YYY": "BBB"}
RES = {"S": "SXX", "D": "DXX", "X": "XXY", "Y": "YYY"}
MARK = {"A": "SD", "B": "X"}
sq2=np.sqrt(2.)

class Model:
 def __init__(self,n,a,b,ka=4,kb=4,L=11,H=6,T=1,M=1,a2=None,pair=False):
  self.n=n; self.a=a; self.b=b; self.M=M; self.target=203.93019067
  self.p=p=(1+a)/2; self.m=m=n-4
  self.pair=pair
  if pair:
   self.t=self.c=self.lam=0.1
   self.box={'D':(a,b),'X':(-1.,b),'Y':(-1.,b)}
   self.m=m=n-2
   self.cnt={'DXX':m,'XXY':2*comb(m,2),'YYY':comb(m,3)}
   self.pairs={'D':1,'X':2*m,'Y':comb(m,2)}
   ROOTS.pop('SSD',None)
   ROOTS.pop('SXX',None)
   TYPES.pop('S',None)
   MARK['A']='D'
  else:
   self.t=t=next(i/1000 for i in range(1,600) if p*(p+(1-p)*i/1000)**2>b**2*(p+(1-p)*(i/1000)**2))
   h=t*t
   self.c=next(i/10000 for i in range(2000,0,-1) if p*(1-p)-2*i/10000*p+((1-p)**2-2*i/10000*p)*h/2-(i/10000)**2*2*h*(1+h/2)**2>0)
   self.lam=math.floor(1000*(1-h)*p/b)/1000 # derivative of 4y.z >= (1-h)*p/b
   self.box={'S':(np.floor(1000*(b-8*self.c*(b-p)/(2*self.c-(b-p))))/1000,b),
             'D':(a,np.ceil(1000*(2*b*b/p-1))/1000),
             'X':(-1.,b),'Y':(-1.,b)}
   self.cnt={'SSD':4,'SXX':4*m,'DXX':2*m,'XXY':4*comb(m,2),'YYY':comb(m,3)}
   self.pairs={'S':4,'D':2,'X':4*m,'Y':comb(m,2)}
  self.mc={j:{t:self.cnt[t]*t.count(j)//w for t in ROOTS if j in t} for j,w in self.pairs.items()}
  self.K={'A':ka,'B':kb}; self.H=H; self.T=T; self.L=L
  self.nvar=0; self.cones=[]; self.first=0; self.psd={}
  self.mu=self.block(1,clarabel.NonnegativeConeT(1))
  self.a2=a2
  if a2 is not None: self.sigma=self.block(1,clarabel.NonnegativeConeT(1))
  self.z=[self.matrix(2) for l in range(L)]
  self.F={i:[self.matrix(kmax-k+1+(k<=self.M)*len(MARK[i])) for k in range(kmax+1)] for i,kmax in self.K.items()}
  self.positive=self.nvar
  self.C={t:self.block(1) for t in ROOTS}
  self.tdeg={p:(min(T,1) if p in "SD" and M>1 else T) for p in TYPES}
  self.st={p+i:self.block(self.tdeg[p]+1) for p in TYPES for i in sorted(set(TYPES[p]))}
  self.h={p+t:self.block((H if p in 'XY' else min(3,H))) for p in TYPES for t in ROOTS if p in t and RES[p]!=t}
  self.q=np.zeros(self.nvar)
  for t,w in self.cnt.items(): self.q[self.C[t]]=-w
  for s in self.z: self.q[s]=[n-m,0,m]
  self.penalty=np.zeros(self.nvar)
  for s in self.psd:
   _,i,j,_=self.psd[s]
   self.penalty[s+np.flatnonzero(i==j)]=1.
 def block(self,d,cone=None):
  s=slice(self.nvar,self.nvar+d); self.nvar+=d
  if cone is not None: self.cones.append(cone)
  return s
 def matrix(self,k):
  s=self.block(k*(k+1)//2,clarabel.PSDTriangleConeT(k))
  J,I=np.tril_indices(k)
  self.psd[s.start]=k,I,J,np.where(I==J,.5,1./sq2)
  return s
 def grid(self,t,g,edges=True):
  def axis(p):
   lo,hi=self.box[p]
   n=g if p in 'XY' else max(4,g//4)
   x=np.cos(np.linspace(0,np.pi,n+1))
   return (lo+hi)/2+(hi-lo)/2*x
  pts=[axis(p) for p in t]
  A=[np.stack(np.meshgrid(*pts)).reshape(3,-1).T]
  if edges:
   for j in range(3):
    i=(j+1)%3; k=(j+2)%3
    x,y,s=np.array(np.meshgrid(pts[i],pts[k],[-1,1])).reshape(3,-1)
    z=x*y+s*np.sqrt(np.maximum(0,(1-x*x)*(1-y*y)))
    lo,hi=self.box[t[j]]; ok=(z>=lo-1e-12)&(z<=hi+1e-12)
    A.append(np.roll(np.stack([z,x,y],axis=1),j,axis=1)[ok])
  X=np.vstack(A);u,v,w=X.T
  ok=(1+2*u*v*w-u*u-v*v-w*w>=-1e-12)
  X=X[ok]
  ix=np.where([t.count(p)>=2 for p in t])[0]
  X[:,ix]=np.sort(X[:,ix],axis=1)
  return np.unique(X.round(13),axis=0)

 def rows(self,t,P):
  npt=len(P)
  A=np.zeros((npt,self.nvar))
  b=np.zeros(npt)
  A[:,self.C[t]]=1.
  def ker(i,U,V,w,r):
   u,p,z=U;v,q,y=V
   B=w-u*v; D=(1-u*u)*(1-v*v)
   W=[np.ones(npt),B]
   K=self.K[i]
   if K<0:return
   hu=chebs(u,K);hv=chebs(v,K)
   for k,s in enumerate(self.F[i]):
    if k>=2: W.append(2*B*W[-1]-D*W[-2])
    f,g=hu[:,:K+1-k],hv[:,:K+1-k]
    if k<=self.M:
     f=np.column_stack([f]+[(z if k==0 else np.ones(npt))*(p==j) for j in MARK[i]])
     g=np.column_stack([g]+[(y if k==0 else np.ones(npt))*(q==j) for j in MARK[i]])
    d,I,J,mul=self.psd[s.start]
    A[:,s]+=(f[:,I]*g[:,J]+f[:,J]*g[:,I])*mul*(r*W[k])[:,None]
  U=[]
  for p,x in zip(t,P.T):
   lo,hi=self.box[p]; y=(2*x-lo-hi)/(hi-lo)
   u=(x,p,y);U.append(u)
   F=(2-2*x)**(-.5)
   def add_h(tt,w):
    s=self.h[p+tt]
    A[:,s]+=w*chebs(y,s.stop-s.start)[:,1:]
   if RES[p]!=t:
    add_h(t,-1.)
   else:
    r=1./self.mc[p][t]
    b+=r*F
    if p=='S': A[:,self.mu]+=r*((x-self.p)+(x-self.p)**2/(4*self.c))[:,None]
    if p=='D' and not self.pair: A[:,self.mu]-=r*self.lam*(x-self.a)[:,None]
    if p=="D" and self.a2 is not None: A[:,self.sigma]+=r*(x-(self.a+self.a2)/2)[:,None]
    for i in TYPES[p]:
     A[:,self.st[p+i]]-=r*((1+x)*F*.5)[:,None]*chebs(y,self.tdeg[p])
     ker(i,u,u,1.,r)
    j=ord(TYPES[p][0])+ord(TYPES[p][1])-2*ord('A')
    A[:,self.z[0].start+j:self.z[-1].stop:3]+=r*(sq2 if j==1 else 2.)*legs(x,self.L)[:,1:]
    for tt,wt in self.mc[p].items():
     if tt!=t:add_h(tt,r*wt)
  for j,i in enumerate(ROOTS[t]):
   u,v,w=U[j],U[(j+1)%3],U[(j+2)%3][0]
   ker(i,u,v,w,2.)
   for x,y in ((u,v),(v,u)):
    A[:,self.st[x[1]+i]]-=((w-x[0]*y[0])*(2-2*y[0])**(-1.5))[:,None]*chebs(x[2],self.tdeg[x[1]])
  return A,b

 def solve(self,D,penalty=1e-6,anchor=None):
  n=self.nvar
  A,b=zip(*(self.rows(t,X) for t,X in D.items()))
  import dense
  A,b=np.vstack(A),np.concatenate(b)
  pen=np.full(n,0.001)
  if self.M>1:
   for s in self.h.values(): pen[s]=2e-2
   for s in self.st.values(): pen[s]=1e-3
  linear=self.q+penalty*self.penalty
  if anchor is not None:
   pen+=.48
   linear-=.48*anchor
  start=time.time()
  nc=self.z[0].start
  idx=np.r_[self.positive:n,nc:self.positive,0:nc]
  for r in (1800.,2600.,3500.,5000.):
   x,z,j,gap,err,bd=dense.solve(-A[:,idx],b,[v[0] for v in self.psd.values()],nc,-linear[idx]/r,pen[idx]/r,tol=4e-9,reg=1e-8,maxiter=80)
   if gap<5e-7: break
  x=x[np.argsort(idx)]
  print('Solve',len(b),j,round(time.time()-start,2),'Δ=',-self.q@x-self.target,'err',err,'gap',gap,flush=True)
  return x,z*r
 def slacks(self,t,X,x):
  vals=[]
  for j in range(0,len(X),4000):
   a,b=self.rows(t,X[j:j+4000])
   vals.append(b-a@x)
  return np.concatenate(vals)
