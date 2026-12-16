"""Refinement conditional on the three-spoke mean. See structure/DELAUNAY.md."""
from big_tables import *
import numpy as np
marks=[(766,770,460,458),(770,775,471,470),(775,780,484,482),(780,785,496,495),(785,790,509,508),(790,793,517,516)]
def buildband(num,eta,rho):
 M,H,p,y=[Q(z,1000) for z in marks[num]]
 dom=domains(105,460)
 dom[7]=(max(Q('.680'),3*M-Q('1.616')),Q('.808'),2)
 dom[8]=(Q('.358'),y,3);dom[10]=(Q('-.49'),p,0)
 # Per-spoke and per-rim additions. In the proof their total is nonpositive.
 a=Q(eta,1000)
 b=Q(rho,1000)
 assert b>=0
 # sum of rim products >= (9M^2-3)/2
 gains=[(0,0),(0,0),(a*(M if a>=0 else H),a),(b*(3*M*M-1)/2,b)]
 P=poly(peak)
 with open('mean%d_%d_%d.gt'%(num,eta,rho),'wb') as f:
  for i,(l,r,flag) in enumerate(dom):
   G=P if flag else polynomials(6)
   u,v=gains[flag]
   G=[G[0].copy()]+G[1:]
   if flag:G[0][1]+=u-v;G[0][3]+=v*Q(1,2)
   f.write(np.array(pieces(l,r,G,5),dtype='<i4').reshape(-1,8,7).transpose(0,2,1).copy().tobytes())
  for bins in [24,40,64,96]:
   for i,(l,r,flag) in enumerate(dom):
    s=np.linspace(float(l),float(r),bins)
    v=(2-2*s)**(-.5)
    if flag:v+=np.polynomial.chebyshev.chebval((s-.56)/.26,np.array(peak)/1e12)
    v+=float(gains[flag][0])-float(gains[flag][1])*s
    f.write(np.c_[-v,2*np.polynomial.legendre.legvander(s,6)[:,1:]].astype('<f4').tobytes())
if __name__=='__main__':
 for j in range(6):
  for k in (sys.argv[1:] or [0]):buildband(j,int(k),0)
