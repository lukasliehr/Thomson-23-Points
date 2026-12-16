from pathlib import Path
import numpy as np,sys,json
from scipy.optimize import linprog
p=json.loads(Path('../peak.json').read_text())
lam=p['lam'][0]/1e12
def basis(t):
 x=(.808-t)/.4958
 return np.stack([x*x,x**4]+[np.maximum(0,(k-t)/(k-.3122))**2 for k in (.47,.51,.56,.63)],-1)
def rest(T):
 u,v,w=T.T
 D=np.sqrt(1-(T*T).sum(1)+2*T.prod(1))
 j=(1+2*T-T.sum(1)[:,None])/D[:,None]
 h=basis(T)@(np.array(p['H'][0])/1e12)
 a=np.arccos((w-u*v)/np.sqrt((1-u*u)*(1-v*v)))
 om=2*np.arctan(D/(1+T.sum(1)))
 b=np.polynomial.chebyshev.chebval((T-.56)/.26,np.array([0]+p['B'][0])/1e12)
 return lam*(om-4*np.pi/42)-(b+h*j).sum(1)-p['floors'][0]/1e12,a
def samples(n=32):
 x=np.linspace(.68,.808,n);y=np.linspace(.358,.516,n)
 u,v,w=np.meshgrid(x,x,y)
 T=np.stack([u,v,w],-1).reshape(-1,3)
 u,v,w=T.T
 D2=1-(T*T).sum(1)+2*T.prod(1)
 q=2*(1-u)*(1-v)*(1-w)
 d2=D2/(D2+q)
 return T[(d2>=.81**2)&(u<=v)&(u+v>=1.49)]
if __name__=='__main__':
 T=samples(40)
 u,v,w=T.T
 r,a=rest(T)
 A=np.stack([np.ones(len(r)),2*np.pi/3-a,(u+v)/2-.766],-1)
 lp=linprog([-1,0,0],A_ub=A,b_ub=r,bounds=[(None,None),(None,None),(0,None)],method='highs',options={'threads':1})
 print(len(T),r.min(),lp.x,3*lp.x[0])
 print(T[lp.ineqlin.marginals<-.00001])
 for t in [.766,.768,.77,.775,.78,.785,.79,.793]:
    V=np.array([[t,t,1.5*t*t-.5]])
    print('equal',V,rest(V)[0]*3)
