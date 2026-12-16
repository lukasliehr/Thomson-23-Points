"""Numerical proposal of proof data only. Verification does not use this script."""
import numpy as np
from numpy.polynomial.chebyshev import chebval
from numpy.polynomial.legendre import legval
from scipy.optimize import minimize
import json,sys,math
from pathlib import Path
N=23
def triple(p):
 a,x,y=p.T
 r=np.pi-3*a
 t=a+r*x;u=a+r*(1-x)*y;v=np.pi-t-u
 f=lambda k:1-.19*(np.sin(k)/np.sin(a))**2
 return f(t),f(u),f(v)
def create(pname):
 h=np.load(pname+'.npz');x=h['x'];d,L,q=map(int,[h['d'],h['L'],h['q']]);f=d//2;m=22-d
 k=4+f
 W=x[k+q+2:k+q+2+6*L].reshape(L,6)
 V=x[k+q+2+6*L:].reshape(L,f+1)
 assert k+q+2+6*L+(f+1)*L==len(x)
 scale=10**12
 Z=np.zeros((L,23,23))
 A=slice(1,d+1);B=slice(d+1,None)
 def broad(z):return z[:,None,None]
 Z[:,0,0]=W[:,0]
 Z[:,0,A]=W[:,1,None]/np.sqrt(2*d)
 Z[:,0,B]=W[:,3,None]/np.sqrt(2*m)
 Z[:,A,B]=broad(W[:,4]/np.sqrt(2*m*d))
 Z[:,B,B]=broad((W[:,5]-V[:,-1])/m)+np.eye(m)[None]*broad(V[:,-1])
 c=np.arange(d);i=c[:,None]-c
 Z[:,A,A]=broad(W[:,2]/d)
 for j in range(1,f+1):Z[:,A,A]+=broad(V[:,j-1]*((1 if j*2==d else 2)/d))*np.cos((2*np.pi*j/d)*i)[None]
 Z[:,A,0]=Z[:,0,A];Z[:,B,0]=Z[:,0,B];Z[:,B,A]=Z[:,A,B].transpose((0,2,1))
 Z=np.rint(Z*scale).astype(np.int64)
 Z+=np.eye(23,dtype=np.int64)[None]*max(100,int(100-np.linalg.eigvalsh(Z*1.)[:,0].min()))
 Z0=Z/scale
 F=lambda t:chebval((t-.56)/.26,x[k+1:])
 cf=x[k+1:k+q+2].copy()
 cand=np.linspace(.312,.81,5001);a=chebval((cand-.56)/.26,cf)
 cf[0]+=max(0,1e-8-a.min())
 F=lambda t:chebval((t-.56)/.26,cf)
 def g(i,j,t):return (2-2*t)**(-.5)-legval(t,np.r_[0,2*Z0[:,i,j]])
 def obj(P):
  t,u,v=triple(P)
  D=np.sqrt(1-t*t-u*u-v*v+2*t*u*v)
  angle=np.arccos((t-u*v)/np.sqrt((1-u*u)*(1-v*v)))
  cost=g(1,2,t)+.5*(g(0,1,u)+g(0,1,v))+x[k]*(angle-2*np.pi/d)-(F(u)*(1+u-t-v)+F(v)*(1+v-t-u))/D
  return cost
 lo=np.arcsin(np.sqrt(.19/(2*(1-.81**2))))
 bounds=[(lo,np.pi/3),(0.,1.),(0.,.5)]
 pp=np.stack(np.meshgrid(*[np.linspace(a,b,47) for a,b in bounds]),axis=-1).reshape(-1,3)
 val=obj(pp);best=val.min()
 for p in pp[np.argsort(val)[:20]]:
  r=minimize(obj,p,bounds=bounds,method='L-BFGS-B',options=dict(ftol=1.e-14))
  best=min(best,r.fun)
 cnt=[d,m,d*m,m*(m-1)//2]+[d//2 if i*2==d else d for i in range(2,f+1)]
 print('star',pname,'samp',x[0]-203.93019067,'sym',np.linalg.norm(Z-Z.transpose(0,2,1)),'qmin',a.min(),'lam',x[k],'face actual',best,'vs',x[1],'diff',best-x[1],flush=True)
 vals=[best]
 for i,j in [(0,d+1),(1,d+1),(d+1,d+2)]+[(1,1+a) for a in range(2,f+1)]:
  t=np.linspace(-1,.541 if i==0 else .81,60001)
  vals.append(np.min(g(i,j,t)))
 tot=cnt@np.array(vals)-np.trace(Z0,axis1=1,axis2=2).sum()
 gap=tot-203.93019067
 print('total',tot,'gap',gap,'vals',vals,'hit',triple(pp[val.argmin()]),'angle',cf,flush=True)
 vals[0]-=.75*gap/d
 for i in range(1,len(vals)):vals[i]-=.15*gap/253
 json.dump(dict(d=d,lam=round(x[k]*scale),corr=np.rint(cf*scale).astype(np.int64).tolist(),z=Z.tolist(),floors=np.floor(np.array(vals)*scale).astype(np.int64).tolist()),open('upper%d.json'%d,'w'),separators=(',',':'))
if __name__=='__main__':create(sys.argv[1])
