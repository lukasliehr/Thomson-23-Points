"""Recover a dyadic witness from sampled solver output. The verifier uses none of this code."""
from model import Model, ROOTS, TYPES, sq2
import json
import sys
import numpy as np
from pathlib import Path
from search import iterate
from numpy.polynomial.chebyshev import chebinterpolate,chebval
def witness(m,path,output):
 x=np.load(path)["x"]
 def score(x):
  return sum(min(0,m.slacks(t,m.grid(t,17),x).min())*m.cnt[t] for t in ROOTS)
 print('Base',-x@m.q-m.target,score(x),flush=True)
 scale=48; s=2**scale
 def dy(v):return np.rint(v*s).astype(int).tolist()
 def gram(q):
  n,i,j,_=m.psd[q.start];R=np.zeros((n,n));R[i,j]=R[j,i]=x[q]/np.where(i==j,1.,sq2)
  e,v=np.linalg.eigh(R);return dy(v*np.sqrt(np.maximum(0,e)))
 vals={'M':m.M,'scale':scale,'C':{t:dy(x[q][0]) for t,q in m.C.items()},
       'mu':dy(x[m.mu][0]),'h':{j:dy(x[q]) for j,q in m.h.items()},
       'st':{j:dy(x[q]) for j,q in m.st.items()},'zonal':[gram(q) for q in m.z],
       'roots':{i:[gram(q) for q in S] for i,S in m.F.items()}, 'approx':{}}
 for p,(lo,hi) in m.box.items():
  def t(z):return (lo+hi)/2+(hi-lo)*z/2
  def f(z):return (2-2*t(z))**(-.5)
  def fh(z):return f(z)*(1+(1+t(z))/2*sum(chebval(z,x[m.st[p+i]]) for i in TYPES[p]))
  def fq(z):return f(z)**3
  h=chebinterpolate(fh,24);q=chebinterpolate(fq,23); grid=np.linspace(-1,1,10001)
  ep=1.1*np.max(abs(fh(grid)-chebval(grid,h)))+1e-10
  er=1.1*np.max(abs(fq(grid)-chebval(grid,q)))+1e-10
  vals['approx'][p]={'h':dy(h),'q':dy(q),'ep':dy(ep),'er':dy(er)}
 if m.pair:
  vals['pair']=[round(v*10000) for v in [m.a,m.b]]
  vals['mu']=0
 else:
  vals['geometry']=[m.n,*(round(v*10000) for v in [m.a,m.b,m.t,m.c,m.lam,m.box['S'][0],m.box['D'][1]])]
  if m.a2 is not None: vals.update(a2=round(m.a2*10000),sigma=dy(x[m.sigma][0]))
 charges = {"SSD":.0002,"SXX":.0009,"DXX":.001,"XXY":.002,"YYY":.001}
 budget=min(.018,(-x@m.q-m.target)*.52)
 for t in ROOTS:
  vals["C"][t]-=round(s*budget*charges[t]/sum(charges[z] for z in ROOTS)/m.cnt[t])
 open(output,'w').write(json.dumps(vals,separators=(',',':'))+'\n')
