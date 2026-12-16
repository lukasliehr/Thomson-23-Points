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
 vals['geometry']=[m.n,*(round(v*10000) for v in [m.a,m.b,m.t,m.c,m.lam,m.box['S'][0],m.box['D'][1]])]
 if m.a2 is not None: vals.update(a2=round(m.a2*10000),sigma=dy(x[m.sigma][0]))
 # Pay small losses up front to reduce the verification tree.
 charges = {17:[.00002,.0001,.0008,.002,.00035],18:[.00005,.0005,.0005,.006,.001]}
 if m.n==18 and m.a==.36: charges[18]=[.00005,.00035,.0002,.00065,.00035]
 if m.n==17 and m.a==.33: charges[17]=[.00005,.0006,.0002,.00175,.00035]
 if m.n==18 and m.a==.35: charges[18]=[.0001,.00018,.00008,.0006,.00018]
 if m.n==17 and m.a==.30: charges[17]=[.00005,.0006,.0002,.001,.00045]
 for t,d in zip(["SSD","SXX","DXX","XXY","YYY"],charges[m.n]):
  vals["C"][t]-=round(s*d/m.cnt[t])
 open(output,'w').write(json.dumps(vals,separators=(',',':'))+'\n')

if __name__ == '__main__':
    n = sys.argv[1]
    if n == "18":
        model = Model(18, .37, .744, 7, 7, L=13, H=8, T=5, M=4)
    elif n == "18-360":
        model = Model(18, .36, .744, 9, 9, L=13, H=9, T=5, M=5)
    elif n == "17-mixed":
        model = Model(17, .30, .734, 9, 9, L=13, H=9, T=5, M=5, a2=.37)
    elif n == "18-mixed":
        model = Model(18, .35, .744, 10, 10, L=13, H=9, T=5, M=5, a2=.37)
    elif n == "17-330":
        model = Model(17, .33, .734, 8, 8, L=13, H=8, T=5, M=5)
    elif n == "17":
        model = Model(17, .35, .734, 7, 7, L=12, H=8, T=4, M=1)
    else:
        raise ValueError("Choose 17, 17-330, 17-mixed, 18, 18-360 or 18-mixed")
    if len(sys.argv) > 2:
        path = Path(sys.argv[2])
    else:
        path = Path(f"search{n}.npz")
        iterate(model, path, {"18-360":22, "17-330":7, "17-mixed":15, "18-mixed":15}.get(n,30))
    if n in ("18-360", "17-330", "17-mixed", "18-mixed"):
        from polish import polish
        polish(model, path, f"polished{n}.npz")
        path = Path(f"polished{n}.npz")
    witness(model, path, f"trial{n}.json")
