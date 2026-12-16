"""Generate the cone variant of the published scalar and vector verifiers."""
from pathlib import Path
import os
base=Path(os.environ['N23_BASE'])
code=(base/'crown/metric.cpp').read_text()
def replace(a,b):
 global code
 assert code.count(a)==1,a
 code=code.replace(a,b)
replace('#include "metric.hpp"','#include "orthant.hpp"')
replace('const int*q,int low,int high','const int*q,double low,double high')
replace('if(added)f.extra=&added->f[nf];','''assert(added);
       const Orthant& piece=added->f[nf];
       CovLocal local;
       f.extra=&local;
       Arc arcs[3][2]; bool allowed[3][2]={};''')
replace('f.z[c].setup(Z[u][v],w.beta[e],sign,w.q[e],axis[e][0],axis[e][1]);','''// Endpoints and the center are exact dyadics with <=20 fractional bits.
          // At most 29 bisections per axis, hence all midpoints and radii are exact.
          double l=axis[e][0],r=axis[e][1],m=piece.m[c].a*1024;
          assert(piece.m[c].a==piece.m[c].b);
          if(m<r){allowed[c][0]=true;arcs[c][0].setup(Z[u][v],w.beta[e],sign,w.q[e],max(l,m),r);}
          if(l<m){allowed[c][1]=true;arcs[c][1].setup(Z[u][v],w.beta[e],sign,w.q[e],l,min(r,m));}''')
a=code.index('       bool ok=f.check(ref-ratio*eps,tol);')
b=code.index('       if(gap>',a)
code=code[:a]+'''       int covered=0;
       double lower=1.e9;
       for(int signs=0;signs<8;signs++){
          bool relevant=true;
          for(int c=0;c<3;c++)relevant&=allowed[c][(signs>>c)&1];
          if(!relevant)continue;
          covered++;
          piece.restrict_to(signs,local);
          for(int c=0;c<3;c++)swap(f.z[c],arcs[c][(signs>>c)&1]);
          bool ok=f.check(ref-ratio*eps,tol);
          for(int c=0;c<3;c++)swap(f.z[c],arcs[c][(signs>>c)&1]);
          nodes+=f.cnt;
          if(!ok||!isfinite(f.minok))return false;
          lower=min(lower,f.minok);
       }
       if(!covered)return false;
       total=total+lower;
       gap+=ref-lower;nf++;
'''+code[b:]
a=code.index('extern "C" int check(');b=code.index('extern "C" int checkcov(')
code=code[:a]+code[b:]
replace('int checkcov(','int checkcone(')
Path('orth_scalar.cpp').write_text(code)
replace('struct Verifier {','#include "orth_octets.hpp"\nstruct Verifier {')
replace('       Face f;','       Eight::Octets f;')
Path('orth_vector.cpp').write_text(code)
raw=(base/'rapid/octets.hpp').read_text()
assert raw.count('struct Octets:public Face{')==1
raw=raw.replace('struct Octets:public Face{','struct Octets:public Face{\n'+(base/'crown/metric8.inc').read_text())
out=[]
for t in raw.splitlines():
    out.append(t)
    if 'for(int i=0;i<3;i++)transfer' in t:
        out.append('       if(extra)residual(*extra,m,t,r,di0,di,val,der);')
assert out.count('       if(extra)residual(*extra,m,t,r,di0,di,val,der);')==1
Path('orth_octets.hpp').write_text('\n'.join(out)+'\n')
