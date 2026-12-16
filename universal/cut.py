from lp import *
from scipy.optimize import minimize
class Rule:
 def __init__(s,L,p,mode=0,h=1):
  s.L=L;s.h=h;s.mode=mode;s.p=p
  s.r=np.array([0,10.]) if not mode else np.array([0.,6.,20.,80.])
  s.knots=np.array([.47,.51,.56,.63]) if not mode else np.array([.4,.43,.45,.47,.49,.51,.53,.55,.57,.60,.63,.66,.69])
  s.w=s.r.size*s.knots.size
  s.cls=np.array(list(it.combinations_with_replacement(range(p),3)))
  s.c=np.eye(p)[s.cls].sum(1)
  s.pairs=np.array(list(it.combinations_with_replacement(range(p),2)))
  s.hp=1 if h==1 else len(s.pairs)
  pid=np.zeros((p,p),int)
  if h!=1:pid[tuple(s.pairs.T)]=pid[tuple(s.pairs[:,::-1].T)]=np.arange(len(s.pairs))
  s.hid=pid[np.roll(s.cls,1,1),np.roll(s.cls,2,1)]
  s.n=1+L+1+2*p+2+s.hp*s.w
  e=np.eye(s.n)
  s.obj=e[0];s.leg=e[1:1+L];s.floor=e[L+1]
  s.lam=e[2+L:2+L+p];s.off=e[2+L+p:2+L+2*p]
  s.weak=e[2+L+2*p:4+L+2*p]
  s.H=e[4+L+2*p:].reshape(s.hp,s.w,s.n)
  s.opt=np.array([np.vstack([s.leg*.5,-s.lam[g],s.c[i]@s.off,-s.weak,s.H[s.hid[i]].reshape(-1,s.n)]) for i,g in enumerate(s.cls)])
  s.bd=[(None,None)]+[(0,None)]*L+[(None,None)]*(1+2*p)+[(0,1.)]*2+[(0,3.)]*(s.w*s.hp)
 def mat(s,t):
  u,v,w=[np.roll(t,i,axis=1) for i in range(3)]
  ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
  J=(1+u-v-w)/np.sqrt(1-(t*t).sum(1)+2*t.prod(1))[:,None]
  F=np.maximum(0,(s.knots-t[:,:,None])/(s.knots-.3122))**2
  A=J[...,None]/(1+s.r*np.abs(J[...,None]))
  H=(F[...,None]*A[:,:,None,:]).reshape(len(t),-1)
  c=legs(t,s.L)[...,1:].sum(1)
  f=.5*((2-2*t)**-.5).sum(1)
  k=(t<.53).sum(1)
  return np.c_[c,ang,np.ones(len(t)),k,np.maximum(k-1,0),H],f
 def optimize(s,tag,req,labels,n=24):
  C,rep=census()
  offset=2*np.pi*s.lam[labels]-np.arange(4,9)[:,None]*s.off[labels]
  A1=s.obj+11.5*s.leg.sum(0)-190*s.floor+C@offset+[26,3]@s.weak
  t=space(n);M,f=s.mat(t)
  z=np.linspace(-1,.5264,5501)
  A0=legs(z,s.L)[:,1:]@s.leg+s.floor
  fp=(2-2*z)**-.5
  idx=np.arange(0,len(z),50);sel=[np.arange(0,len(t),max(1,len(t)//145)) for g in s.cls]
  for step in range(65):
   A=np.vstack([A0[idx],A1[req]]+[M[p]@s.opt[j] for j,p in enumerate(sel)])
   rhs=np.concatenate([fp[idx],np.zeros(req.sum())]+[f[p] for p in sel])
   res=linprog(-s.obj,A_ub=csc_matrix(A),b_ub=rhs,bounds=s.bd,options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9,'threads':1})
   assert res.success,res.message
   X=res.x
   sl=fp-A0@X;idx=np.union1d(idx,np.argsort(sl)[:10])
   vals=f[:,None]-M@(s.opt@X).T
   worst=vals.min(0)
   if step%6==0:print(step,len(A),X[0]-U,sl.min(),worst.min(),flush=True)
   if min(sl.min(),worst.min())>=-2e-8: break
   for j in np.flatnonzero(worst<-1e-8):
    ix=np.argpartition(vals[:,j],8)[:8]
    sel[j]=np.union1d(sel[j],ix)
  gain=(X[0]-U)-A1@X
  print('gap',X[0]-U,'coverage',rep[gain>.005].sum(),'weak',s.weak@X,'lam',s.lam@X,'off',s.off@X,'active',np.sum(s.H@X>1.e-7),flush=True)
  print('minima',[(str(g),round(v,5),np.round(t[k],4).tolist()) for g,v,k in zip(s.cls,worst,vals.argmin(0))],flush=True)
  np.savez(tag+'.npz',X=X,C=C,rep=rep,gain=gain,Y=s.opt@X,H=s.H@X)
  return X
if __name__=='__main__':
 C,rep=census()
 for v in sys.argv[1:]:
  n,L,p,mode,h,b=map(int,v.split(','))
  s=Rule(L,p,mode,h)
  labels={1:[0]*5,2:[0,0,1,1,1],3:[0,0,1,1,2],4:[0,1,2,2,3],5:list(range(5))}[p]
  s.optimize(v,C@[1,0,0,1,2]>=b,labels,n)
