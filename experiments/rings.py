"""Numerical reconnaissance for the star reduction. No proof input.
Regular equal-latitude links only. Lower bounds from these sampled constraints
are NOT valid continuum bounds."""
import numpy as np,math,scipy.sparse as sp,clarabel as cl
from numpy.polynomial.legendre import legvander as legs
from numpy.polynomial import Legendre
def search(t,n,D=13,b=.808,k=32,verbose=False):
 p=np.sqrt((1-t)/(1+t))
 a=np.linspace(0,np.pi/n,k); u=np.linspace(-1,.53,3*k)
 u,a=np.array(np.meshgrid(u,a)).reshape(2,-1)
 V=u[:,None]*t+np.sqrt((1-u[:,None]**2)*(1-t**2))*np.cos(a[:,None]+np.arange(n)*2*np.pi/n)
 ok=(V.max(1)<=b)&(np.sqrt((1-u)/(1+u))>=p*np.cos(a-np.pi/n)/np.cos(np.pi/n))
 a,u,V=a[ok],u[ok],V[ok]
 f=lambda t:(2-2*t)**(-.5)
 c=t*t+(1-t*t)*np.cos(np.arange(1,n)*2*np.pi/n)
 cost=n*(f(t)+.5*f(c).sum()); central=n*((1-t*t)*f(t)**3+t*((1-c)*f(c)**3).sum())
 demand=f(u)+f(V).sum(1)
 force=((u[:,None]-t*V)*f(V)**3).sum(1)
 sizes=[d//n+1 for d in range(1,D+1)]
 B=np.column_stack([np.sqrt((1+int(j>0))*math.factorial(d-j)/math.factorial(d+j))*Legendre.basis(d).deriv(j)(u)*np.cos(j*a)*(1-u*u)**(j/2) for d in range(1,D+1) for j in range(0,d+1,n)])
 h=np.arange(D+1); w=np.arange(sum(sizes))+len(h); y=np.arange(D)+len(h)+len(w)
 I=np.eye(2+D*2+1+len(w))
 m=22-n
 obj=-m*(m-1)/2*I[0]+m/2*I[h[1:]].sum(0)+I[y].sum(0)-m*I[-1]-central*I[-2]
 g=np.linspace(-1,b,2701)
 A=[legs(g,D)@I[h],I[-1]-B@I[w]-force[:,None]*I[-2]]
 rhs=[f(g),demand]
 C=[cl.NonnegativeConeT(len(g)+len(u))]
 for l,s in enumerate(sizes):
  z=I[y[l]];r=I[l+1];v=I[w[sum(sizes[:l]):sum(sizes[:l+1])]]
  A.append(np.vstack([-z-r,r-z,np.sqrt(2)*v]));rhs.append(np.zeros(s+2));C.append(cl.SecondOrderConeT(s+2))
 st=cl.DefaultSettings();st.verbose=False;st.max_threads=1
 result=cl.DefaultSolver(sp.csc_matrix((len(I),len(I))),obj,sp.csc_matrix(np.vstack(A)),np.concatenate(rhs),C,st).solve()
 val=cost-result.obj_val-203.93019067
 if verbose: print(n,t,len(V),result.status,val,result.x[-2],flush=True)
 return val
def sweep():
 for d in range(3,9):
  p=np.sqrt(1/.81**2-1)*np.cos(np.pi/d)
  tlo=(1-p*p)/(1+p*p)
  w=np.cos(2*np.pi/d)
  hi=min(.808,np.sqrt((.808-w)/(1-w)))
  r=np.linspace(tlo,hi,13)
  s=[search(t,d,k=21) for t in r]
  m=int(np.nanargmin(s))
  print('degree',d,'domain',tlo,hi,'min sample',r[m],s[m],np.array(s).round(5),flush=True)
  search(r[m],d,D=16,k=53,verbose=True)
if __name__=='__main__':sweep()
