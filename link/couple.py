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
src0=Path('../stage3/inputs/queue').read_bytes().splitlines()
def extract():
 d={}
 for file in sorted(glob.glob('../stage3/runs/a?.rec')):
  s=np.fromfile(file,'<i4')
  for row in s[:len(s)//4135*4135].reshape(-1,4135):
   if True:d[int(row[0])]=row[2:].copy()
 return d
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
@lru_cache(None)
def func():
 lib=ct.CDLL('./pivot.so'); ev=lib.evaluate
 ev.argtypes=[ptr]*6+[ct.c_int,ct.c_double,ptr];ev.restype=ct.c_double
 return ev
def improve(s,X,steps=4,verbose=False):
 tic=time.process_time()
 fac=np.full((6,24,23),.8)
 fac[:,0]=np.array([.047,.057,.08,.106,.18,.31])[:,None]
 l,h,b,m,r=map(float,os.getenv('SC','0.52,0.77,0.055,0.83,0.165').split(','))
 scale=np.r_[fac.ravel(),np.repeat(l,23),np.tile(np.r_[np.repeat(h,6),np.repeat(h*1.6,6)],63),np.tile(np.r_[np.repeat(b,6),np.repeat(.42*b,4)],63),np.tile([m,m,r],63)]
 bounds=[(None,None)]*3312+[(-3/l,3/l)]*23+[(0,1.1/h)]*756+[(-.5/b,.5/b)]*630
 for ok in s.active:bounds+=[(0,1.8/m),(0,1.8/m),(-1/r,1/r)] if ok else [(0,0)]*3
 v0=pts(5)[::3]
 active=np.tile(v0[None,:],(42,1,1))
 x=s.setup(X)
 gf=np.zeros_like(x);out=ct.c_double()
 ev=func();V=s.ids
 for it,(n,num,mu,ni) in enumerate([(12,64,.00017,350),(15,80,.000066,420),(18,100,.000029,440),(22,124,.000013,490),(26,150,.000006,570),(30,176,.000003,650),(34,200,.0000014,850)][:steps]):
  pair=s.pairs(num)
  M,Z=s.coeff(x);A=pts(n)
  vv=M@A.T
  good=np.argpartition(vv,110,axis=1)[:,:110]
  prior=np.einsum('ijk,ik->ij',active,M)
  near=np.argsort(prior,axis=1)[:,:64]
  active=np.ascontiguousarray(np.concatenate([np.tile(v0[None,:],(42,1,1)),A[good],active[np.arange(42)[:,None],near]],axis=1))
  offsets=np.arange(43,dtype=np.int32)*active.shape[1]
  assert x.size==4910 and active.shape[2]==97
  def obj(xx):
   u=xx*scale
   v=ev(V.ctypes.data,u.ctypes.data,gf.ctypes.data,active.ctypes.data,offsets.ctypes.data,pair.ctypes.data,num,mu,ct.byref(out))
   gf[3312:3335]-=2*np.pi
   return -v+2*np.pi*u[3312:3335].sum(), -gf*scale
  xi,c,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('ITS',1))),m=16,bounds=bounds,factr=1e5,pgtol=1.e-10)
  x=xi*scale
  if verbose:
   raw,_=s.price(x,*s.coeff(x))
   print('st',it,info['nit'],round(-c,7),round(raw,7),round(time.process_time()-tic,3),flush=True)
 x[:3312]=np.rint(x[:3312]*2**25)/2**25
 x[3312:]=np.rint(x[3312:]*2**28)/2**28
 raw,goal=s.price(x,*s.coeff(x),n=33,num=420)
 arr=np.r_[x[:3312]*2**25,x[3312:]*2**28,goal*2**28]
 assert abs(arr).max()<2**31
 return raw,np.rint(arr).astype('<i4')
if __name__=='__main__':
 data=extract()
 for i in map(int,sys.argv[2:]):
  t=time.process_time()
  s=Instance(src0[i])
  x=s.setup(data[i])
  y0,_=s.price(x,*s.coeff(x))
  raw,w=improve(s,data[i],int(sys.argv[1]),True)
  print('full',i,round(y0,6),round(raw,6),round(raw-y0,6),round(time.process_time()-t,3),flush=True)
  w.tofile(f'results/{i}.c')
