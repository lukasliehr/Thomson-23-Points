import numpy as np
from itertools import combinations as choose
I,J=np.triu_indices(23,1)
U=203.930190663
def adj(g):
 assert len(g)==44 and g[0]==86
 a=np.zeros((23,23),np.int32)
 a[np.tril_indices(23,-1)]=np.unpackbits(np.frombuffer(g[1:],"u1")-63).reshape(-1,8)[:,2:].flatten()[:253]
 return a+a.T
def H(x):
 a=(.808-x)/.4958
 return np.stack([a*a,a**4]+[np.maximum(0,(k-x)/(k-.3122))**2 for k in (.47,.51,.56,.63)],-1)
def space(n):
 # Uniform grids on the Euclidean angle simplex over n plane levels
 lmin=np.arcsin(np.sqrt(.192/(2*(1-.81**2))))
 l=np.linspace(lmin,np.pi/3,n)
 i,j=np.triu_indices(2*n+1)
 a=l[:,None,None]+(np.pi-3*l[:,None,None])*np.stack([i,j-i,2*n-j],1)[None,:,:]/(2*n)
 return np.unique((1-(.192/np.sin(l)**2)[:,None,None]*np.sin(a)**2).reshape(-1,3).round(12),axis=0)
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
