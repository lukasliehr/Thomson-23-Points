"""Generate locally scaled radial Chebyshev approximations."""
import sys,json,numpy as np
from numpy.polynomial.chebyshev import chebinterpolate,chebval
data=json.load(open(sys.argv[1]))
s=2**data['scale']
def dy(v):return np.rint(v*s).astype(int).tolist()
data['segments']={}
for p in 'XY':
 lo,hi=-1,data['pair'][1]/10000
 data['segments'][p]=[]
 for j in [0,1]:
  def z(x):return (x-1)/2+j
  def t(x):return (lo+hi)/2+(hi-lo)*z(x)/2
  def f(x):return (2-2*t(x))**-.5
  def fh(x):return f(x)*(1+(1+t(x))/2*sum(chebval(z(x),np.array(data['st'][p+i])/s) for i in ('AB' if p=='X' else 'BB')))
  def fq(x):return f(x)**3
  h=chebinterpolate(fh,24);q=chebinterpolate(fq,23); grid=np.linspace(-1,1,10001)
  ep=1.1*np.max(abs(fh(grid)-chebval(grid,h)))+1e-10
  er=1.1*np.max(abs(fq(grid)-chebval(grid,q)))+1e-10
  data['segments'][p].append({'h':dy(h),'q':dy(q),'ep':dy(ep),'er':dy(er)})
if len(sys.argv)>3:
 for p,v in zip(['DXX','XXY','YYY'],sys.argv[3:]):
  data['C'][p]+=round(float(v)*s/{'DXX':21,'XXY':420,'YYY':1330}[p])
json.dump(data,open(sys.argv[2],'w'),separators=(',',':'))
