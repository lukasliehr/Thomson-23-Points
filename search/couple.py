"""Refinement of unresolved graphs by transferring cost to nonedges for single hinges."""
import numpy as np,sys,json,ctypes as ct,os,time,math,itertools
from pathlib import Path
from scipy.optimize import fmin_l_bfgs_b
from numpy.polynomial.legendre import legvander as Le
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'stage3'))
from domain import I,J,adj,mat,H,doms,space,U
from numpy.polynomial.chebyshev import chebvander as Ch
ptr=ct.c_void_p
def C(x):return Ch((x-.56)/.26,10)[...,1:]
from scipy.ndimage import minimum_filter
from functools import lru_cache
import glob
base=Path(os.environ['N23_BASE'])
src0=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
def compact(X):
 u,v,w=[np.roll(X,i,axis=1) for i in range(3)]
 d=np.sqrt(1-u*u-v*v-w*w+2*u*v*w)
 a=np.arctan2(d,u-v*w)
 z=(1+u-v-w)/d
 y=np.clip((.69-u)/.24,0.,1.);y=y*y*(3-2*y)
 p=(v+w)/np.sqrt(2+2*u)
 h=d/np.sqrt(1-u*u)
 v=np.stack([y*(p-.75),(1-y)*(h-.60),-.5*y],axis=-1)
 m=np.concatenate([a[...,None],-Le(X,6)[...,1:],-H(X)*z[...,None],-H(X)*(z/(1+10*np.abs(z)))[...,None],C(X),v],axis=2)
 return np.ascontiguousarray(np.c_[.5*((2-2*u)**(-.5)).sum(1),m.reshape(len(X),-1)])
@lru_cache(None)
def pts(n):
 return compact(space(n))
class Instance:
 def __init__(s,line):
  s.line=line
  A=s.A=adj(line).astype(np.int32)
  F,E,D,T=mat(A);s.F,s.E,s.D=F,E,D
  sign=s.sign=np.where(np.arange(126).reshape(-1,3)==T[D,0],1,-1)
  R=s.R=np.flatnonzero(A[I,J]==0)
  rr=np.zeros((23,23),int); rr[I,J]=rr[J,I]=np.arange(253)
  opp=s.opp=np.full(190,-1,dtype='i')
  for e,p in enumerate(E):
   a,b=np.flatnonzero(A[I[p]]*A[J[p]])
   i=np.searchsorted(R,rr[a,b]);assert R[i]==rr[a,b]
   if opp[i]<0:opp[i]=e
  s.active=np.isin(np.arange(63),opp)
  s.ids=np.ascontiguousarray(np.r_[np.c_[I,J].ravel(),F.ravel(),D.ravel(),sign.ravel(),E,R,opp],dtype='i4')
  s.bounds=doms(A)[R]
 def setup(s,X):
  if len(X)==4952:return np.r_[X[:3312]/2**25,X[3312:4910]/2**28]
  Hq=np.c_[X[3335:3713].reshape(63,6),np.zeros((63,6))]
  Bq=np.c_[X[3713:4091].reshape(63,6),np.zeros((63,4))]
  return np.r_[X[:3312]/2**25,X[3312:3335]/2**28,Hq.ravel()/2**28,Bq.ravel()/2**28,np.zeros(189)]
 def coeff(s,x):
  f=x[:3312].reshape(6,24,23)
  Z=(f.transpose(0,2,1)@f)[:,I,J].T
  w=x[4721:].reshape(63,3);q=x[3335:4091].reshape(63,12);b=x[4091:4721].reshape(63,10)
  M=np.concatenate([x[3312:3335][s.F][...,None],Z[s.E[s.D]],q[s.D],b[s.D]*s.sign[...,None],w[s.D]],axis=2)
  return np.c_[np.ones(42),M.reshape(42,-1)],Z
 def pairs(s,n):
  t=np.linspace(*s.bounds.T,n).T
  V=-2*Le(t,6);V[...,0]=1/np.sqrt(2-2*t)
  y=np.zeros((190,2,n,10));y[:,:,:,:7]=V[:,None,:,:]
  y[:,0,:,7]=1.5-np.sqrt(2+2*t)
  y[:,1,:,8]=1.2-np.sqrt(2-2*t)
  y[:,0,:,9]=1.
  return y
 def price(s,x,M,Z,n=23,num=241):
  vals=(M@pts(n).T).min(1)
  h=np.zeros((190,3))
  h[s.opp>=0]=x[4721:].reshape(63,3)[s.opp[s.opp>=0]]
  coeff=np.c_[np.ones(190),Z[s.R],h]
  cost=np.einsum('ijkl,il->ijk',s.pairs(num),coeff).min(axis=(1,2))
  raw=vals.sum()+cost.sum()-(x[:3312]@x[:3312])-2*np.pi*x[3312:3335].sum()-U
  return raw,vals-23*np.pi/63*x[3312:3335][s.F].sum(1)
