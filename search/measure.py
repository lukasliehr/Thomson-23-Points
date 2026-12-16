"""Numerical probes of deficit-band domains for graph 600."""
import os,sys
from gtest import *
def hot(k,a,b,offset):
  X=floor()
  for h,score in offset.items():X[orbit==h,0]=max(319,min(top(h)-1,top(h)-b+score))
  X[r0[k],1]=top(k)-a+offset[k]
  assert np.all(X[:,0]<X[:,1]),(k,a,b,X)
  return X
def warm(k):
 return np.fromfile(f"seeds/l{k}_{top(k)-4}_{top(k)}.bin",'<i4')
def choices(c,w):
 v=c.points(w);return [(int(e),int(orbit[e]),m,float(round(z,6))) for e,(m,z) in list(v.items())[:6]]
def offsets(start,mode):
 if mode==0:return {h:{37:38,38:28,39:19,40:9}.get(h,0) for h in range(start,48)}
 if mode==1:return {h:0 for h in range(start,48)}
 if mode==2:return {h:{37:28,38:28,39:19,40:9}.get(h,0) for h in range(start,48)}
 if mode==3:return {h:{37:16,38:16,39:13,40:7}.get(h,0) for h in range(start,48)}
 if mode==4:return {h:{37:10,38:10,39:10,40:9}.get(h,0) for h in range(start,48)}
