"""Numerical fitting of the six incident triangle corrections."""
import numpy as np,os,sys,json,time,math,itertools
from pathlib import Path
src=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[2]))
sys.path.insert(0,str(src/'faces'))
import faceLP
faceLP.b=.808;faceLP.c=.81
d=json.loads((src/'angles/peak.json').read_text())
L=d['lam'][0]/1e12; H=np.array(d['H'][0])*1.e-12; B=np.array([0]+d['B'][0])*1.e-12;cut=d['floors'][0]*1.e-12
def basis(t):
 x=(.808-t)/.4958
 return np.stack([x*x,x**4]+[np.maximum(0,(k-t)/(k-.3122))**2 for k in (.47,.51,.56,.63)],-1)
def cheb(t,n,center=.56,scale=.26):return np.polynomial.chebyshev.chebvander((t-center)/scale,n)[:,1:]
def C(t):return 2*np.polynomial.chebyshev.chebval((t-.56)/.26,B)+11952782772e-12
def delta(T):
 return np.sqrt(1-(T*T).sum(1)+2*T.prod(1))
def mat(T,pole):
 u,v,w=T.T;D=delta(T);s=T.sum(1)
 J=(1+2*T-s[:,None])/D[:,None]
 bf=basis(T)@H;bf[:,2]=0
 if pole:bf.fill(0)
 r=L*(2*np.arctan(D/(1+s))-4*np.pi/42)-cut-(np.polynomial.chebyshev.chebval((T-.56)/.26,B)+bf*J).sum(1)
 ang=np.arctan2(D,w-u*v)-2*np.pi/3
 A=np.zeros((len(T),n))
 A[:,0]=ang if pole else 0
 z=(.516-w)/.158
 A[:,1:4]=-J[:,2,None]*np.column_stack([np.ones(len(z)),z,z*z])
 if pole:
  A[:,4:7]=-(cheb(u,3,.744,.064)+cheb(v,3,.744,.064))
  A[:,7:10]=-cheb(w,3,.437,.079)
 else:
  A[:,10:13]=-cheb(w,3,.437,.079)
  A[:,13:19]=-cheb(u,6)-cheb(v,6)
 return A,r
def sample(k,kind):
 if kind==0 or kind==1:
  u,v,w=np.meshgrid(np.linspace(.68,.808,k),np.linspace(.68,.808,k),np.linspace(.3122,.560,k))
  P=np.stack([u.ravel(),v.ravel(),w.ravel()],1);P=P[P[:,0]<=P[:,1]]
  if kind==1:
   u,v,w=P.T
   D=1+2*u*v*w-u*u-v*v-w*w
   P=P[(D>=.81**2*(D+2*(1-u)*(1-v)*(1-w)))&(u+v>=1.49)]
  Q=faceLP.grid(k)
  Q=np.vstack([Q[:,i] for i in itertools.permutations(range(3))])
  Q=Q[(Q[:,0]<=Q[:,1])&(Q[:,2]>=.3122)&(Q[:,2]<=.560)]
  a,b,w=np.meshgrid(np.linspace(.3122,.808,k),np.linspace(.3122,.808,k),[.3122,.560])
  T=np.stack([a.ravel(),b.ravel(),w.ravel()],-1)
  a,b,w=T.T; D=1+2*a*b*w-a*a-b*b-w*w
  Q=np.vstack([Q,T[(D>=.81**2*(D+2*(1-a)*(1-b)*(1-w)))&(a<=b)]])
  return P,Q

n=19
