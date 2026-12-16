"""Export dyadic factors and directed shares for a pair histogram inequality."""
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebinterpolate,chebval
import sys,json
sys.path.insert(0,str(Path(__file__).parent.resolve().parent/'counts'))
from search import Model

def export(path):
 raw=np.load(path)
 n,a,b,K,L,st,J=raw['args'];n,K,L,st,J=map(int,(n,K,L,st,J))
 m=Model(n,a,b,K,'m',L,st,0)
 w=raw['x']; q=m.off[0]; x=np.r_[w[:q],w[q+6*J:m.gamma+6*J],1.]
 bits=49; unit=1<<bits
 def enc(t):return np.rint(unit*np.asarray(t)).astype('int64').tolist()
 def factor(A):
  eig,U=np.linalg.eigh(A)
  return enc(U*np.sqrt(np.maximum(0,eig)))
 matrices=m.matrices(x)
 roots=[factor(M) for M in matrices[:K+1]]
 zonal=enc(np.sqrt(np.maximum(0,x[m.z:m.gamma])))
 c=enc(x[0]+m.U/m.C+n/m.C*x[m.z:m.gamma].sum())
 stc=x[1:1+2*st].reshape(2,st)
 approx=[]
 for (lo,hi),lc in zip(((-1,a),(a,b)),stc):
  def f(y):return (lo+hi+(hi-lo)*y)/2
  h=chebinterpolate(lambda y:(1+(1+f(y))*chebval(y,lc))*(2-2*f(y))**(-.5),24)
  qq=chebinterpolate(lambda y:(2-2*f(y))**(-1.5),23)
  approx.append(dict(h=enc(h),q=enc(qq),ep=enc(2.e-10),er=enc(3.e-9)))
 out=dict(n=n,theta=str(a),cap=str(b),scale=bits,roots=roots,noncontact=m.neg,zonal=zonal,
          st=enc(stc),factors={},approx=approx,constant=c,linear=[0]*4,name=str(raw['test']),
          shares=enc(w[q:q+6*J].reshape(2,3,J)),coeff=enc(np.maximum(w[m.gamma+6*J:],0)),
          pair_loss=enc(float(raw['loss'])*1.01+5.e-10),degree=raw['d'].tolist(),common=raw['cap'].tolist(),gap=list(map(str,raw['gap'])))
 if 'typed' in raw and raw['typed'].size:
  w=raw['typed']; out['free']=enc(w[:4]); out['degree_psd']=[]
  for xx,xy,yy in w[4:].reshape(-1,3):
   out['degree_psd'].append(factor(np.array([[xx,xy/np.sqrt(2)],[xy/np.sqrt(2),yy]])))
 if 'bins' in raw and int(raw['bins'])>=0:
  import bins
  _,values=bins.evaluate(path)
  out['pair_table']=enc(values)
  out['pair_loss']=enc(2.e-9)
  out['name']='bins'
 Path(path).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':
 for path in sys.argv[1:]:export(path)
