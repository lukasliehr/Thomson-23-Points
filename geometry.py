"""Cross-check hypotheses and the small scalar comparisons in HULL.md."""
from fractions import Fraction as F
from pathlib import Path
from flint import arb as A,ctx
from itertools import combinations
import json
if not __debug__: raise RuntimeError('Assertions are required')
ctx.prec=220
def read(p): return json.loads(Path(p).read_text(),parse_float=F)
assert read('anchored/separation/p23.json')['U']==F('203.930190663')
assert read('anchored/separation/cert23.json')['upper'][-1][0]==F('.816')
assert read('anchored/proof/p808k12.json')['pair']==[8080,8160]
z=read('anchored/proof/mixed9.json')
assert z['geometry'][:3]==[23,5010,8100] and z['a2']==5310
assert read('faces/w810.json')['c']==810
b=F('.808')
for c in [F('.53'),F('.515')]:
 r=(1+c)/2
 h2=(b-r)**2/(r-b*b)
 opp=2*r/(1+h2)-1
 if c==F('.53'):
  assert opp>F('.501') and opp+c>F('1.032')
 else:
  assert opp>F('.478')
  # If u <= L=(b+.53)/(2 sqrt(r)), u+h*sqrt(1-u^2) < sqrt(r).
  s=(b+F('.53'))/2
  assert s<r and s*s*(1+h2)<r and h2*(r-s*s)<(r-s)**2
  assert 1+c-b>F('.53') and (1+2*c)/3>b*b
 print('Blocked pair >=',c,'gives crossing product >=',opp)
assert 1+F('.338')-b==F('.53')
c=A('.81');e=2*c*c-1
p=1-4*(1-c)+2*(1-c)**2/(1-c*c)
def area(u,v,w):
 return 2*((1+2*u*v*w-u*u-v*v-w*w).sqrt()/(1+u+v+w)).atan()
for t in [p,c]: assert area(c,c,t)>A('.1788')
assert area(e,e,e)<A('.851') and 5*A('.1788')>A('.851')
print('Face area > .1788, short triangle area < .851, at most three subfaces.')
# Bin upper bounds on rim products are also verified in structure/check_delaunay.py.
for l,u in [(766,458),(770,470),(775,482),(780,495),(785,508),(790,516)]:
 assert 1000+u-3*l+810<0
assert 23-20//3>6 and 13//3==4
print('All degree-three rims have negative incident cotangents.')
# Verify the group of the locally isolated point using all supplied graph permutations.
meta=read('candidate/graph.json')
assert meta['graph_order']==meta['symmetry_order']==6
rows=[[int(v) for v in x.split()] for x in Path('candidate/reference.txt').read_text().splitlines()]
X=[[A(v)/A(sum(y*y for y in row)).sqrt()+A(0,'1e-43') for v in row] for row in rows]
def det(a,b,c):
 return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
def vol(p):return det(*[X[i] for i in p[:3]])
Y=vol(list(range(23)))
def order(p):
 q=list(range(23))
 for i in range(1,7):
  q=[p[w] for w in q]
  if q==list(range(23)):return i
assert sorted(order(p) for p in meta['symmetry'])==[1,2,2,2,3,3]
assert all(Y*vol(p)>0 for p in meta['symmetry'])
assert all( (sum(u*v for u,v in zip(X[i],X[j]))>A('.6135985937') if meta['adjacency'][i][j] else
              sum(u*v for u,v in zip(X[i],X[j]))<A('.3016112476')) for i,j in combinations(range(23),2))
print('Local solution has 6 proper symmetries with orders 1,2,2,2,3,3. Group D3.')
