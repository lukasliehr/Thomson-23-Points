"""Refined domains for a full hull with 23 core vertices (no insertions)."""
from big_tables import *
import numpy as np
dom=domains(105,460)
dom[6:]=[(Q(-1),Q(h),0) for h in ('0','-.259','-.690','-.950')]+[(Q('-.8051'),Q('.460'),0)]
# The last case just reuses type 1, which has lower endpoint 2*(.3122)^2-1
assert len(dom)==11
P=poly(peak)
with open('paths.gt','wb') as f:
 for l,r,flag in dom:
  seq=np.array(pieces(l,r,P if flag else polynomials(6),5),dtype='<i4')
  f.write(seq.reshape(-1,8,7).transpose(0,2,1).copy().tobytes())
 for b in [24,40,64,96]:
  for l,r,flag in dom:
   s=np.linspace(float(l),float(r),b)
   v=(2-2*s)**(-.5)
   if flag:v+=np.polynomial.chebyshev.chebval((s-.56)/.26,np.array(peak)/1e12)
   f.write(np.c_[-v,2*np.polynomial.legendre.legvander(s,6)[:,1:]].astype('<f4').tobytes())
