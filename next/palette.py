"""Generate verified per-edge tables and untrusted proposal values for full 23-vertex hulls."""
from big_tables import *
from itertools import combinations_with_replacement
from flint import arb as R,ctx
import numpy as np
ctx.prec=128
def generate(path):
 d=json.loads((base/('angles/'+path+'.json')).read_text())
 labels=d['degrees']
 assert labels==list(range(labels[0],labels[0]+3))
 pairs=list(combinations_with_replacement(labels,2));tri=list(combinations_with_replacement(labels,3))
 arrays=[]
 for u,v in pairs:
  def charge(a):
   b=d['B'][3*pairs.index((u,v))+labels.index(a)]
   c=d['floors'][tri.index(tuple(sorted((u,v,a))))]
   return [Q(c,3)]+list(map(Q,b))
  for i,j in pairs:
   arrays.append([a+b for a,b in zip(charge(i),charge(j))])
 degs=[]
 for h in range(3,9):
  k=min(max(h,labels[0]),labels[-1])
  lam=d['lam'][labels.index(k)]
  val=2*R.pi()*R(lam)*(h-k)/(k*10**12)
  degs.append(int((val*2**56).lower().floor().unique_fmpz()))
 with open(path+'.pt','wb') as f:
  f.write(np.array([labels[0]]+degs,dtype='<i8').tobytes())
  lo=Q('.3122');hi=Q('.808')
  for coeff in arrays:
   pp=poly(coeff)
   seq=np.array(pieces(lo,hi,pp[:1],5),dtype='<i4')
   f.write(seq.tobytes())
   for bins in [24,40,64,96]:
    s=np.linspace(float(lo),float(hi),bins)
    y=(2-2*s)**(-.5)+np.polynomial.chebyshev.chebval((s-.56)/.26,np.array(coeff,dtype=float)/10**12)
    f.write((-y).astype('<f4').tobytes())
for tag in sys.argv[1:] or ['low','high','deg']:generate(tag)
