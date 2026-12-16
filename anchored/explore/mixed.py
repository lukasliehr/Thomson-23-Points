from discover import *
from polish import polish
from math import floor
from pathlib import Path
from search import iterate

a,b,a2=.501,.810,.531
k=int(sys.argv[1])
m=Model(23,a,b,k,k,L=15,H=11,T=7,M=5,a2=a2)
p0,p2=(1+a)/2,(1+a2)/2
p=m.p=floor(10000*np.sqrt(p0*p2))/10000
h=m.t**2
c=m.c=next(v/10000 for v in range(1600,0,-1) if p0*(1-p2)-2*(v/10000)*p+((1-p0)*(1-p2)-2*(v/10000)*p)*h/2-(v/10000)**2*2*h*(1+h/2)**2>0)
m.box['S']=(floor(1000*(b-8*c*(b-p)/(2*c-(b-p))))/1000,b)
# replace the diagonal contribution by -lambda*(x-(a+a2)/2)
class Mixed(Model):
 def rows(self,t,P):
  A,z=super().rows(t,P)
  if t=="DXX": A[:,self.mu]+=self.lam*(a2-a)/2/self.mc['D']['DXX']
  return A,z
m.__class__=Mixed
name=f"mixed{k}"
n=int(sys.argv[2])
if n>0:
 iterate(m,name+'.npz',n)
polish(m,name+'.npz',name+'p.npz')
fn='../proof/'+name+'.json'
witness(m,name+'p.npz',fn)
d=json.load(open(fn)); d["mixed"]=round(p*10000); json.dump(d,open(fn,'w'),separators=(',',':'))
