"""Rational check of the vacant-cap obstruction, followed by integer subdivision.
The variable r is the chord of an actual pair. The other coordinates are
products with a hypothetical vacant-cap centre. Requires python-flint."""
from flint import fmpq as Q,fmpq_mpoly_ctx
import json,sys,subprocess
from pathlib import Path
if not __debug__: raise RuntimeError("Enable assertions")
D=2**44
def test(path,exe):
 d=json.loads(Path(path).read_text());K=d['K'];L=d['L']
 assert K in range(1,15) and L in range(1,21) and type(d['c'])==int
 c=Q(d['c'],1000); assert 0<c<1
 # Use the same proved b=102/125 in all cases. 303/500 is a strict lower enclosure of sqrt(2-2b).
 assert Q(303,500)**2<2-2*Q(102,125)
 ring=fmpq_mpoly_ctx.get(('x','y','z'))
 x,y,z=ring.gens()
 one=0*x+1
 u,v=[(c-1+(c+1)*i)/2 for i in [x,y]]
 r=(1303+697*z)/1000
 t=1-r**2/2
 def poly(w):
  B=[one,w]
  while len(B)<K+1:B.append(2*w*B[-1]-B[-2])
  return B
 B,C=poly(x),poly(y)
 R,S=1-u**2,1-v**2
 H=[one,t-u*v]
 for k in range(2,K+1):H.append(2*H[1]*H[-1]-R*S*H[-2])
 # Each multiplier acts identically at every point.
 def vect(a,n):
  assert len(a)==n and all(type(y) is int for y in a)
  return [Q(y,D) for y in a]
 a=vect(d['force'],K+1);w=vect(d['leg'],L)
 assert min(w)>=0
 form=lambda a,p:sum(q*f for q,f in zip(a,p))
 threshold=Q(20393019067,100000000)
 P=r*r+(v-t*u)*form(a,B)+(u-t*v)*form(a,C)
 # Harmonic sums of the actual configuration.
 E=-threshold*one/253
 Z=[one,t]
 for i in range(2,L+1):Z.append(((2*i-1)*t*Z[-1]-(i-1)*Z[-2])/i)
 E-=sum(j*(2*Z[i]+Q(1,11)) for i,j in enumerate(w,1))
 assert len(d['factors'])==K+1
 for k,A in enumerate(d['factors']):
  n=K+1-k
  assert len(A)==n
  for row in A:
   y=vect(row,n)
   f,g=form(y,B),form(y,C)
   E-=2*H[k]*f*g+(R**k*f*f+S**k*g*g)/22
 P+=r**3*E
 assert P.degrees()[0]<=28 and P.degrees()[1]<=28 and P.degrees()[2]<=43
 scale=2**49
 rows=[]
 for ijk,w in P.to_dict().items():
  rows.append((*ijk,int(w.p)*scale//int(w.q)))
 print('Checking cap obstruction, constant',c,'degrees',P.degrees(),'terms',len(rows),'norm bits',sum(abs(row[3]) for row in rows).bit_length(),flush=True)
 wire=[str(d['c'])+' '+str(len(rows))]+[' '.join(map(str,row)) for row in rows]
 subprocess.run([exe],input='\n'.join(wire)+'\n',text=True,check=True)
 print('Proved for every unit y some x.y >',c,flush=True)
if __name__=='__main__': test(sys.argv[1],sys.argv[2])
