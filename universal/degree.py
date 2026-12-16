"""Non-rigorous search, triangular inequalities with an affine function of counts."""
import numpy as np,sys,json,os,itertools as it,math
from pathlib import Path
from scipy.optimize import linprog
from numpy.polynomial.legendre import legvander as legs
from scipy.sparse import csc_matrix
U=203.930190663
base=Path(os.environ['N23_BASE'])
def census():
 r=np.loadtxt(base/'census/degrees.csv',skiprows=1,delimiter=',',dtype=int); m=r[r[:,0]==23]
 a,b,c=m[:,1:4].T
 t=12-2*a+b+2*c
 return np.stack([a,t,23-a-t-b-c,b,c],1),m[:,4]
def space(n):
 lmin=np.arcsin(np.sqrt(.192/(2*(1-.81**2))))
 l=np.linspace(lmin,np.pi/3,n)
 i,j=np.triu_indices(2*n+1)
 a=l[:,None,None]+(np.pi-3*l[:,None,None])*np.stack([i,j-i,2*n-j],1)[None,:,:]/(2*n)
 return np.unique((1-(.192/np.sin(l)**2)[:,None,None]*np.sin(a)**2).reshape(-1,3).round(12),axis=0)
def rules(n,L,mode):
 t=space(n);u,v,w=[np.roll(t,i,axis=1) for i in range(3)]
 ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
 J=(1+u-v-w)/np.sqrt(1-(t*t).sum(1)+2*t.prod(1))[:,None]
 a=(.808-t)/.4958
 h=np.stack([a*a,a**4]+[np.maximum(0,(k-t)/(k-.3122))**2 for k in (.47,.51,.56,.63)],-1)
 H=J[...,None]*h
 if mode:H=np.concatenate([H,H/(1+10*np.abs(J[...,None]))],-1)
 z=np.linspace(-1,.5264,3001)
 fp=(2-2*z)**-.5;fc=.5*((2-2*t)**-.5).sum(1)
 d=np.arange(4,9); E=np.eye(5)
 cls=np.array(list(it.combinations_with_replacement(range(5),3)))
 counts=np.eye(5)[cls].sum(1)
 pairs=np.array(list(it.combinations_with_replacement(range(5),2)))
 pid=np.empty((5,5),int);pid[pairs[:,0],pairs[:,1]]=pid[pairs[:,1],pairs[:,0]]=np.arange(15)
 hh=pid[np.roll(cls,1,1),np.roll(cls,2,1)]
 N=W=1 if mode<2 else 15
 if W==1:hh*=0
 K=H.shape[2];nvar=1+L+1+10+W*K
 vec=np.eye(nvar); bH=vec[12+L:].reshape(W,K,nvar)
 # x = obj, Legendre coefficients >=0, nonedge floor, lambda, offsets, H
 A0=legs(z,L)[:,1:]@vec[1:L+1]+vec[L+1]
 coeff=.5*legs(t,L)[...,1:].sum(1)
 F=np.c_[coeff,H.sum(1)]
 first=coeff@vec[1:L+1]
 countsG,rep=census()
 A1=vec[0]+11.5*vec[1:L+1].sum(0)-190*vec[L+1]+2*np.pi*countsG@vec[L+2:L+7]-(countsG*d)@vec[L+7:L+12]
 init=np.arange(0,len(t),max(1,len(t)//20))
 loc=[init for c in cls]
 def matrix(pos,j):
  T=first[pos]+counts[j]@vec[L+7:L+12]-ang[pos]@vec[L+2:L+7][cls[j]]
  return T+H[pos].reshape(len(pos),-1)@bH[hh[j]].reshape(-1,nvar)
 X=np.zeros(nvar);X[L+2:L+7]=.5
 bound=[(None,None)]+[(0,None)]*L+[(None,None)]*11+[(0,1.)]*(W*K)
 # Fix the arbitrary shift by setting one offset
 def solve(req):
  nonlocal X,loc
  indices=list(range(0,len(z),25))
  sub=countsG[req]
  for i in range(48):
   a=np.vstack([A0[indices],A1[req]]+[matrix(p,j) for j,p in enumerate(loc)])
   f=np.concatenate([fp[indices],np.zeros(req.sum())]+[fc[p] for p in loc])
   r=linprog(-vec[0],A_ub=csc_matrix(a),b_ub=f,bounds=bound,options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9,'threads':1})
   assert r.success,r.message
   X=r.x
   sl=fp-A0@X;indices=list(np.union1d(indices,np.argsort(sl)[:10]))
   Y=np.concatenate([X[L+2:L+7][cls],-X[L+7:L+12][cls],-X[L+12:].reshape(W,K)[hh].reshape(len(cls),-1)],1)
   margin=(fc-first@X)[:,None]+np.c_[ang,np.ones_like(ang),H.reshape(len(t),-1)]@Y.T
   worst=margin.min(0)
   if i%4==0:print('step',i,(len(f),len(t)),round(X[0]-U,7),round(worst.min(),8),round(sl.min(),8),flush=True)
   if min(sl.min(),worst.min())>=-2e-8: break
   for j in np.flatnonzero(worst<-1e-8):
    idx=np.argpartition(margin[:,j],8)[:8]
    loc[j]=np.union1d(loc[j],idx)
  gap=(X[0]-U)-A1@X
  print('gap',X[0]-U,'coverage',rep[gap>.001].sum(),'max defects left',np.max(countsG[gap<=.001],0),'worst patterns',sub[np.argsort(gap[req])[:2]].tolist(),'parameters',np.round(X[:L+12],6),flush=True)
  return gap
 return solve
if __name__=='__main__':
 n,L,mode=map(int,sys.argv[1:4])
 C,R=census();solve=rules(n,L,mode)
 for p in sys.argv[4:]:
  s=int(p[1:]);m=C@dict(b=[1,0,0,1,2],a=[1,0,0,0,0],h=[0,0,0,1,2],c=[1,0,0,0,1],e=[0,0,0,0,1])[p[0]]
  solve(m>=s)
