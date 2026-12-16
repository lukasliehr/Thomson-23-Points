"""Exploratory one-dimensional projection of the two face tests."""
from pathlib import Path
import numpy as np,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'faces'))
import faceLP as f
from numpy.polynomial.chebyshev import chebvander as Ch,chebval
from scipy.optimize import linprog
f.b=.808
p=np.loadtxt('../N23/points.txt')
a=(p@p.T)[np.triu_indices(23,1)];a=a[a>.53]
tri=f.grid(32)
t,u,v=tri.T
D=np.sqrt(1-t*t-u*u-v*v+2*t*u*v)
Omega=2*np.arctan(D/(1+t+u+v))-4*np.pi/42
def solve(n=6,q=6,extra=0):
 V=lambda a,n:Ch((a-.56)/.26,n)
 hinge=(1+2*tri-tri.sum(1)[:,None])/D[:,None]
 G=V(tri,n).sum(1)
 H=(V(tri,q)*hinge[:,:,None]).sum(1)
 z=np.linspace(.312,.81,500)
 A=np.vstack([np.c_[G,H],np.c_[np.zeros((len(z),n+1)),-V(z,q)]])
 b=np.r_[Omega,np.zeros(len(z))]
 r=linprog(-np.r_[2*V(a,n).sum(0)+extra*V(np.linspace(.351,.55,10),n).sum(0),np.zeros(q+1)],A_ub=A,b_ub=b,bounds=[(-2,2)]*(n+q+2),method='highs',options={'threads':1})
 print(n,q,extra,'trial loss',-2*V(a,n).sum(0)@r.x[:n+1],np.round(r.x,7),'cost',np.round(2*V(np.arange(.32,.815,.04),n)@r.x[:n+1],4),flush=True)
 np.savez('share%d_%d.npz'%(n,extra*100),F=r.x[:n+1],H=r.x[n+1:])
for e in [0,.1,.3,1]:solve(extra=e)
