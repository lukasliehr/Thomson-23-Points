"""Form exact denominator-ratio tables for the projected area polynomial and Legendre factors."""
from pathlib import Path
import math,sys,struct,json
from fractions import Fraction as Q
import array
import os
base=Path(os.environ.get('N23_BASE','../release/N23-research' if Path('../release').exists() else '..'))
sys.path.insert(0,str(base/'references/study/zonal'))
from table import polynomials,bernstein,parts,chord
old=json.loads((base/'faces/shared.json').read_text())['F']
new=[11732305040,-68050475672,-22808683318,-13242048798,-3778974158,-924865392,-858694740]
def poly(coeff,angleweight=100):
 pp=polynomials(6)
 c=[Q(0)]*14;c[0]=Q(1)
 x,y=[Q(1)],[Q(22,13),Q(-25,13)]
 for h in coeff:
  for i,k in enumerate(x):c[2*i+1]+=k*Q(h,10**12)*Q(angleweight,100)
  z=[Q(0)]*(len(y)+1)
  for i,k in enumerate(y):
   z[i]+=Q(44,13)*k
   z[i+1]-=Q(50,13)*k
  for i,k in enumerate(x):z[i]-=k
  x,y=y,z
 return [c]+pp[1:]
def pieces(lo,hi,pp,depth):
 a,b=Q(chord(hi),10**9),Q(chord(lo)+1,10**9)
 assert 0<a<=b and a*a<=2-2*hi and b*b>=2-2*lo
 buf=[]
 for seg in zip(*[parts(bernstein(p,a,b,13),depth) for p in pp+[[Q(0),Q(1)]]], strict=True):
  for row in zip(*seg,strict=True):
   assert row[-1]>0
   piece=[v*2**26//row[-1] for v in row[:-1]]
   assert max(map(abs,piece))<=2**28
   buf.append(piece)
 assert len(buf)==14*(1<<depth)
 return buf
def gen(path,coeff,w=100,cap0=338,cap1=515):
 P=poly(coeff,w)
 t=Q(3122,10000)
 dom=[(-1,Q(cap0,1000),False)]+[(2*m*t*t/(1+(m-1)*Q(808,1000))-1,Q(cap1 if m==1 else 530,1000),False) for m in range(1,5)]
 dom.extend([(t,Q('.808'),True),(-1,Q('.517'),False),(Q('.68'),Q('.808'),True)])
 with open(path,'wb') as f:
  for depth in (2,4,5):
   for j,(lo,hi,edge) in enumerate(dom):
    data=pieces(lo,hi,P if edge else polynomials(6),depth)
    assert len(data)%8==0
    f.write(array.array('i',[x for i in range(0,len(data),8) for col in zip(*data[i:i+8]) for x in col]))
if __name__=='__main__':
 assert sys.byteorder=='little' and array.array('i').itemsize==4
 for k,q,w in [('new',new,100),('old',old,90)]:
  gen(k+'.table',q,w)
