import os,sys,json
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial.legendre import legvander as legs
from numpy.polynomial.chebyshev import chebval
from pathlib import Path
N=23;I,J=np.triu_indices(23,1)
prev=Path('../release/N23-research') if Path('../release').exists() else Path('..')
F=np.array(json.loads((prev/'faces/shared.json').read_text())['F'])/10**12
U=203.930190663
def adj(line):
 n=line[0]-63
 A=np.zeros((N,N))
 A[np.tril_indices(n,-1)]=np.unpackbits(np.frombuffer(line[1:],dtype='u1')-63).reshape(-1,8)[:,2:].flatten()[:n*(n-1)//2]
 return A+A.T
def data(num):
 ans=[]
 for f in ['experiments/pilot','experiments/core22','experiments/core19','maps/small','maps/min5']:
  raw=(prev/(f+'.g6')).read_bytes().splitlines();a=np.array(list(map(adj,raw)))
  if 'min5' in f:a=a[(a.sum(1)<=6).all(1)]
  ans.append(a[:num])
 return np.vstack(ans)
def domains(A):
 c=np.minimum((A@A)[:,I,J].astype(int),4)
 c=np.where(A[:,I,J],5,c)
 c=np.where(A.sum(1)[:,J]==0,6,c)
 c=np.where(A.sum(1)[:,I]==0,7,c)
 return c
def space(slot,L=1025):
 if slot==6:return np.r_[np.linspace(-1,.517,L),np.linspace(.680,.808,L)]
 if slot==7:return np.linspace(-1,.517,L)
 return np.linspace(-1+2*slot*.3122**2/(1+(slot-1)*.808),[.338,.515,.53,.53,.53][slot],L) if slot<5 else np.linspace(.3122,.808,L)
def fe(t,f,w):
 return (2-2*t)**(-.5)+2*w*chebval((t-.56)/.26,F)*((f==5)|((f==6)&(t>.6)))
def lp(w,K=14,edges=63):
 # find coefficients use LP on all pairs with fixed edge count
 cols=[];rhs=[]
 for i,s in enumerate([2,5]):
  t=np.linspace(-1,.53,5001) if i==0 else space(s,5001)
  S=np.zeros((len(t),2)); S[:,i]=1
  cols.append(np.c_[S,legs(t,K)[:,1:]])
  rhs.extend(fe(t,s,w))
 cost=np.r_[-(253-edges),-edges,np.full(K,11.5)]
 res=linprog(cost,A_ub=np.vstack(cols),b_ub=rhs,bounds=[(None,None)]*2+[(0,None)]*K,options={'threads':1})
 return res.x[2:],-res.fun-U
def curves(h,w,eta):
 out=[]
 for c in range(8):
  t=space(c)
  v=(fe(t,c,w)-(legs(t,len(h))[:,1:]+1/22)@h)/eta-t*t
  ids=[]
  for j in range(len(t)):
   while len(ids)>1:
    a,b=ids[-2:]
    if (v[j]-v[b])*(t[b]-t[a])>(v[b]-v[a])*(t[j]-t[b]):break
    ids.pop()
   ids.append(j)
  t=t[ids[::-1]];v=v[ids[::-1]]
  out.append([t,v])
 return out
def run(A,h,w,eta,steps=35,mu=.5,init=0):
 h=h.copy();h[1]-=2*eta/3;C=curves(h,w,eta);s=domains(A)
 vectors=[]
 for i,(t,v) in enumerate(C):
  x=-.5*np.diff(v)/np.diff(t)
  r=np.c_[x-mu*t[:-1],x-mu*t[1:]].ravel()
  vectors.append((s==i,t,v,x,r))
 X=np.zeros_like(A)
 X[:,I,J]=np.array([-.65,-.08,.17,.19,.25,.69,0,0])[s]
 X+=X.transpose(0,2,1).copy()
 d=np.arange(N);X[:,d,d]=1
 if init==1:
  D=A.sum(1)
  X=A-np.eye(23)*D[:,None,:]+np.eye(23)*5
  X-=np.ones_like(X)*.15
 if init==2:X=np.zeros_like(A)
 previous=X.copy()
 best=np.full(len(A),-1e9)
 outs={}
 for k in range(1,steps+1):
  eig,V=np.linalg.eigh(X)
  E=eig[:,-3:]
  sh=(N-E.sum(1))/3
  P=V[:,:,-3:]
  r=np.maximum(0,E+sh[:,None])
  score=X[:,d,d].sum(1)-N*.5+N*sh-.5*(r*r).sum(1)
  G=(P*r[:,None,:])@P.transpose(0,2,1)
  T=X-mu*G
  T[:,d,d]+=mu
  items=np.zeros((len(X),253))
  Z=T[:,I,J].copy()
  for mask,t,v,sw,sr in vectors:
   x=X[:,I,J][mask];idx=np.searchsorted(sw,x)
   items[mask]=v[idx]+2*x*t[idx]
   x=Z[mask];idx=np.searchsorted(sr,x)
   w0=x+mu*t[idx//2];w0[idx%2==1]=sw[idx[idx%2==1]//2]
   Z[mask]=w0
  score+=items.sum(1)
  best=np.maximum(best,eta*score-U)
  if k in [1,3,5,10,15,20,30,40,50,steps]:outs[k]=best.copy()
  T[:,I,J]=Z;T[:,J,I]=Z
  X=T+(.74 if k>2 else .3)*(T-previous);previous=T
 return outs
if __name__=='__main__':
 A=data(6)
 for w in [0,.15,.25,.35,.45,.6]:
  h,base=lp(w)
  print('w',w,base,h.round(5))
  for eta in [.002,.010,.03]:
   y=run(A,h,w,eta,40,init=2)
   print(eta,np.array([np.median(x.reshape(5,-1),axis=1) for i,x in y.items() if i in (5,15,40)]).round(3))
if os.environ.get('NEWF'):
 F[:]=np.array([35196915120/3, -68050475672,-22808683318,-13242048798,-3778974158,-924865392,-858694740])/2e12
