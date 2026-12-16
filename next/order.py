"""Generate higher harmonic variants of the finite one-insertion and 23-vertex residual tests.
This file is for research pilots, not needed by the first-stage proof."""
import sys
from pathlib import Path
from big_tables import *
import numpy as np
order=int(sys.argv[1])
assert order in (10,14)
W=(order+1)*8
home=Path('k'+str(order));home.mkdir(exist_ok=True)
def write(name,s): (home/name).write_text(s)
def src(name):return Path(name).read_text()
s=src('screen.h').replace('K=6,','K='+str(order)+',')
s=s.replace('b[7][8]','b[K+1][8]').replace('assert(sizeof(Block)==256)','assert(sizeof(Block)%64==0)').replace('assert(sizeof(Wire)==224)','assert(sizeof(Wire)==(K+1)*32)').replace('assert(sizeof(Table)==7','assert(sizeof(Table)==(K+1)')
write('screen.h',s)
s=src('predict.h').replace('float w[K][41]','float w[6][41]').replace('for(int k=0;k<K;k++){','for(int k=0;k<6;k++){')
s=s.replace('\n }\n};','''
   for(int l=6;l<K;l++)for(int i=0;i<24;i++)for(int j=0;j<N;j++)
       F.x[l][i][j]=.002f*(i==0)+.002f*sinf(.7237f*(i+21)*(j+26)*(l+7));
 }
};''')
write('predict.h',s)
prec='.047f,.057f,.08f,.106f,.18f,.31f'+',.55f'*(order-6)
s=src('solve.h').replace('t[MAXG][7]','t[MAXG][K+1]').replace('.047f,.057f,.08f,.106f,.18f,.31f',prec)
write('solve.h',s)
s=src('bonus.h').replace('rows[11][56]',f'rows[11][{W}]').replace('b*7*sizeof','b*(K+1)*sizeof').replace('.047f,.057f,.08f,.106f,.18f,.31f',prec)
write('bonus.h',s)
for name in ['means.cpp','bgroup.cpp']:
 s=src(name).replace('assert(string(argv[4])=="strong.gt"||string(argv[4])=="push.gt");','')
 write(name,s)
def make():
 dom=domains(105,460)
 pp=polynomials(order)
 pe=poly(peak);pe.extend(pp[7:])
 with open(home/'peak.gt','wb') as f:
  for i,(l,r,flag) in enumerate(dom):
   co=pe if flag else pp
   a,b=Q(chord(r),10**9),Q(chord(l)+1,10**9)
   assert 0<a<=b and a*a<=2-2*r and b*b>=2-2*l
   buf=[]
   for seg in zip(*[parts(bernstein(p,a,b,2*order+1),5) for p in co+[[Q(0),Q(1)]]], strict=True):
    for row in zip(*seg,strict=True):
     assert row[-1]>0
     piece=[v*2**26//row[-1] for v in row[:-1]]
     assert max(map(abs,piece))<=2**28
     buf.append(piece)
   assert len(buf)==8*W
   f.write(np.array(buf,dtype='<i4').reshape(-1,8,1+order).transpose(0,2,1).copy().tobytes())
  for bins in [24,40,64,96]:
   for i,(l,r,flag) in enumerate(dom):
    s=np.linspace(float(l),float(r),bins)
    v=(2-2*s)**(-.5)
    if flag:v+=np.polynomial.chebyshev.chebval((s-.56)/.26,np.array(peak)/1e12)
    f.write(np.c_[-v,2*np.polynomial.legendre.legvander(s,order)[:,1:]].astype('<f4').tobytes())
make()
