"""Branch proof on dyadic intervals for single edges. Keep one selected opposite per nonedge."""
from itertools import combinations as choose
from couple import *
import json,lzma
lib=ct.CDLL('./cuts.so');tester=lib.onbox
tester.argtypes=[ct.c_char_p,ptr,ptr,ptr];tester.restype=ct.c_int
def domain(cuts):
 q=np.tile(np.array([319,828],dtype='<i4'),(63,1))
 for e,k,t in cuts:
  assert 0<=e<63 and k in [0,1] and q[e,0]<t<q[e,1]
  q[e,k]=t
 return q
def verify(i,w,cuts):
 v=np.zeros(5)
 d=domain(cuts)
 assert 0<=i<len(src0) and w.size==4952 and w.dtype==np.int32 and w.flags.c_contiguous
 ok=tester(src0[i],w.ctypes.data,v.ctypes.data,d.ctypes.data)
 return ok,v
@lru_cache(None)
def dense(n):return space(n)
class Box(Instance):
 def __init__(s,line,cuts):
  super().__init__(line)
  s.limits=domain(cuts)/1024
  s.limits[:,0]=np.maximum(s.limits[:,0],.3122)
  s.limits[:,1]=np.minimum(s.limits[:,1],.808)
  s.narrow={}
  for e,w,val in cuts:
   for j,k in np.argwhere(s.D==e):
    s.narrow[j]=s.limits[s.D[j]]
  # improve the necessary ranges of common-neighbor pairs
  low=np.zeros_like(s.A,dtype=float);low[I[s.E],J[s.E]]=s.limits[:,0];low+=low.T.copy()
  for k,p in enumerate(s.R):
    a=I[p];b=J[p];nn=np.flatnonzero(s.A[a]*s.A[b]);m=len(nn)
    if m:
     coef=(low[a,nn]+low[b,nn]).sum()
     s.bounds[k,0]=max(s.bounds[k,0],coef**2/(2*m*(1+.808*(m-1)))-1)
     if all(low[x,y]>=.528 for x,y in choose(nn,2) if s.A[x,y]):s.bounds[k,1]=min(s.bounds[k,1],.498)
 def subtables(s,n):
    out={}
    for f,q in s.narrow.items():
     u=dense(n)
     ok=np.all((u>=q[:,0]-1.e-10)&(u<=q[:,1]+1.e-10),axis=1)
     z=np.stack(np.meshgrid(*[np.linspace(*r,n) for r in q]),-1).reshape(-1,3)
     D=1-(z*z).sum(1)+2*z.prod(1)
     z=z[.3439*D>=1.3122*np.prod(1-z,axis=1)-1e-11]
     out[f]=compact(np.vstack([u[ok],z]))
    return out
 def price(s,x,M,Z,n=23,num=241):
  raw,v=super().price(x,M,Z,n,num)
  for f,A in s.subtables(n).items():
    y=(A@M[f]).min()-23*np.pi/63*x[3312:3335][s.F[f]].sum()
    raw+=y-v[f];v[f]=y
  return raw,v
