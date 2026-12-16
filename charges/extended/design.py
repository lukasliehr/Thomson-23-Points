"""Numerical proposal search. The continuous checker must re-evaluate every inequality."""
import numpy as np,sys,json,ctypes as ct,os,time,math,itertools
from pathlib import Path
from scipy.optimize import minimize
B0=Path(os.environ.get("N23_BASE",".."))
sys.path.insert(0,str(B0/'maps'))
from probe import adj,I,J
from scipy.optimize import fmin_l_bfgs_b
from itertools import combinations as choose
from numpy.polynomial.chebyshev import chebvander as Ch
from numpy.polynomial.legendre import legvander as Le
U=203.930190663
lib=ct.CDLL('./fit.so')
ptr=ct.c_void_p
lib.start.argtypes=[ct.c_char_p,ptr]
lib.eval.argtypes=[ptr,ptr,ptr,ptr,ptr,ptr,ct.c_double,ct.c_double,ct.c_int,ct.c_int,ct.c_int,ptr,ptr]
lib.eval.restype=ct.c_double
sc=1.e12
def read(name):return json.loads((B0/'angles'/(name+'.json')).read_text())
def C(x):return Ch((x-.56)/.26,10)[...,1:]
def H(x):
 a=(.808-x)/.4958
 return np.stack([a*a,a**4]+[np.maximum(0,(k-x)/(k-.3122))**2 for k in (.47,.51,.56,.63)],-1)
def shape(p):
 u,v,w=[np.roll(p,i,axis=1) for i in range(3)]
 ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
 J=(1+u-v-w)/np.sqrt(1-(p*p).sum(1)+2*p.prod(1))[:,None]
 base=H(p); JJ=J[:,:,None]
 q=np.concatenate([-base*JJ,-base*JJ/(1+10*np.abs(JJ))],axis=2)
 return np.concatenate([ang-23*np.pi/63,q.reshape(-1,36),-C(p).reshape(-1,30)],1)
def space(n):
 # Uniform grids on the Euclidean angle simplex over n plane levels
 lmin=np.arcsin(np.sqrt(.192/(2*(1-.81**2))))
 l=np.linspace(lmin,np.pi/3,n)
 i,j=np.triu_indices(2*n+1)
 a=l[:,None,None]+(np.pi-3*l[:,None,None])*np.stack([i,j-i,2*n-j],1)[None,:,:]/(2*n)
 return np.unique((1-(.192/np.sin(l)**2)[:,None,None]*np.sin(a)**2).reshape(-1,3).round(12),axis=0)
from functools import lru_cache
@lru_cache(None)
def grid(n):
 P=space(n)
 return np.ascontiguousarray(shape(P)),P
def mat(A):
 tri=np.array([(i,j,k) for i,j,k in choose(range(23),3) if A[i,j] and A[j,k] and A[i,k]])
 assert len(tri)==42 and (A@A)[A>0].max()==2
 rev=-np.ones((23,23),int);rev[I,J]=rev[J,I]=np.arange(253)
 ee=np.flatnonzero(A[I,J]);assert len(ee)==63
 key=np.full(253,-1);key[ee]=np.arange(63)
 te=key[rev[np.roll(tri,1,1),np.roll(tri,2,1)]];assert (te>=0).all() and (np.bincount(te.ravel())==2).all()
 fs=np.sort(np.argsort(te.ravel()).reshape(63,2),axis=1)
 return tri,ee,te,fs
def doms(A):
 B=A@A;B3=A@B;B4=A@B3;B5=A@B4
 d=[]
 for i,j in zip(I,J):
  c=B[i,j]
  if A[i,j]:l,h=.3122,.808
  else:
   l=2*c*.3122**2/(1+(c-1)*.808)-1 if c else -1
   if c:
    q=np.flatnonzero(A[i]*A[j]);opp=any(A[k,u] for k,u in choose(q,2))
    h=.5264 if opp else .460
   else:h=.105 if B3[i,j]>=2 else 0 if B3[i,j] else -.259 if B4[i,j] else -.690 if B5[i,j] else -.950
  d.append([l,h])
 return np.array(d)
def spectrum(t):
 co=2*Le(t,6);co[:,:,0]=-(2-2*t)**(-.5)
 return np.ascontiguousarray(co)
def initial(A,tri,te,ee,start='low'):
 d=A.sum(1)
 data=read(start); cols=data['degrees']
 cl=np.clip(d,cols[0],cols[-1]);col=cl-cols[0]
 v=list(itertools.combinations_with_replacement(cols,2))
 lam=np.array(data['lam'])[col]
 ii=[v.index(tuple(sorted((cl[I[p]],cl[J[p]])))) for p in ee]
 h=np.array(data['H'])[ii]
 b=np.array(data['B'])[np.array(ii)[te]*len(cols)+col[tri]]
 h=np.c_[h,np.zeros_like(h)]
 b=np.concatenate([b,np.zeros((42,3,4))],axis=2)
 return np.r_[lam,h.ravel(),b.ravel()]/sc
def problem(line):
 A=adj(line).astype(np.int32)
 tri,ee,te,fs=mat(A)
 ang=initial(A,tri,te,ee,os.environ.get('INIT','low'))
 weights=np.array([.047,.057,.08,.106,.18,.31])
 F=np.zeros((6,24,23))
 lib.start(line,F.ctypes.data)
 F[:,0]/=weights[:,None]
 x=np.r_[ang,F.ravel()]
 off=len(ang)
 fac=np.full_like(F,.8);fac[:,0]=weights[:,None]
 scales=np.r_[np.full(23,.017),np.tile(np.r_[np.full(6,.036),np.full(6,float(os.environ.get('GS','.06')))],63),np.tile(np.r_[np.full(6,.007),np.full(4,float(os.environ.get('TS','.003')))],126),fac.ravel()]
 x[off:]=F.ravel()*(np.tile(np.r_[1.,np.full(23,1.25)],6).repeat(23))
 extra=np.r_[np.full(23,float(os.environ.get('LAM',1.))),np.full(756,float(os.environ.get('H',1.))),np.full(1260,float(os.environ.get('BS',1.))),np.ones(F.size)]
 targs=np.ascontiguousarray(np.r_[tri.ravel(),ee,te.ravel(),fs.ravel(),I,J,A.sum(1)],dtype='i4')
 return A,tri,ee,te,fs,x,scales,extra,targs,doms(A)
def ids(tri,te):
 return np.c_[tri,23+(12*te[:,:,None]+np.arange(12)).reshape(-1,36),779+np.arange(1260).reshape(42,-1)]
def fit(line,path,steps=6,show=True):
 A,tri,ee,te,fs,x,scale,extra,targs,dom=problem(line)
 idx=ids(tri,te)
 tic=time.monotonic()
 V=scale*extra;x=x/extra
 x[:2039]/=scale[:2039]
 scales=np.ascontiguousarray(V)
 bd=[(-1.,1.)]*23+[(0.,.4)]*756+[(-.25,.25)]*1260
 bd=[(a/v,b/v) for (a,b),v in zip(bd,scales)]+[(None,None)]*3312
 v0=grid(5)[0]
 subset=np.tile(v0[None,:],(42,1,1))
 init=True
 points=None
 for it in range(steps):
  n,n1,npick,mu,ni=[(9,24,90,.0012,160),(12,32,90,.00055,210),(15,48,90,.00025,270),(18,64,100,.00012,300),(24,85,110,.00006,380),(27,96,125,.00003,450),(31,128,160,.000015,600),(34,145,170,.000008,720)][it]
  mu*=float(os.environ.get('RATE',1));ni=int(ni*float(os.environ.get('ITER',1)))
  ang=x[:2039]*scales[:2039]
  M,P=grid(n)
  Z=ang[idx]
  y=Z@M.T
  pot=np.argpartition(y,npick,axis=1)[:,:npick]
  if not it:base=np.tile(v0[::2][None,:],(42,1,1))
  subset=np.concatenate([base,M[pot]],axis=1)
  base=np.concatenate([base,M[np.argsort(y,axis=1)[:,:12]]],axis=1)
  t=np.linspace(dom[:,0],dom[:,1],n1).T
  spe=spectrum(t)
  ev=np.ascontiguousarray(C(t[ee[0]]))
  gr=np.empty(len(x));vals=np.empty(253);fv=np.empty(42)
  def obj(x):
   v=lib.eval(x.ctypes.data,gr.ctypes.data,targs.ctypes.data,spe.ctypes.data,ev.ctypes.data,subset.ctypes.data,mu,mu*float(os.environ.get('FRAC',.13)),n1,subset.shape[1],0,scales.ctypes.data,vals.ctypes.data)
   return v,gr.copy()
  x,value,info=fmin_l_bfgs_b(obj,x,maxiter=ni,bounds=bd,m=13,factr=1e5,pgtol=1.e-10)
  obj(x)
  d=x*scales
  Z=d[idx]
  val=(Z@M.T).min(1)
  sub=np.einsum('ij,ikj->ik',Z,subset).min(1)
  F=d[2039:].reshape(6,24,23)
  G=F.transpose(0,2,1)@F
  raw=val.sum()-np.sum(F*F)-vals.sum()-U+np.pi*((A.sum(1)*23/63-2)@d[:23])
  if show:print(path,it,round(time.monotonic()-tic,2),info['nit'],round(-value,6),round(raw,6),round((val-sub).sum(),6),np.round([d[:23].min(),d[:23].max()],4),flush=True)
  if path:np.savez(path+'.npz',x=d,line=line,val=val,negpair=vals)
 return raw,d
if __name__=='__main__':
 tag=sys.argv[1]
 lines=(Path('inputs/m5') if tag.startswith('g') else Path('inputs/queue')).read_bytes().splitlines()
 fit(lines[int(tag.lstrip('g'))],sys.argv[2],int(sys.argv[3]))
