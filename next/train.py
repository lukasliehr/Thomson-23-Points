"""Find harmonic gram-factor templates using aggregate subgradient constraints."""
from prox import *
from scipy.optimize import minimize
import time,os
def polyfeatures(A,deg=4,mode=1):
 n=len(A)
 d=A.sum(-1); u=(d-5.5)/2;u[d==0]=0
 s=domains(A)
 I0=np.eye(N)[None,:,:]
 def diag(v):return v[:,:,None]*I0
 def outer(v,q):return v[:,:,None]*q[:,None,:]
 B=A/np.sqrt(np.maximum(1,outer(d,d)))
 X=[np.ones_like(d),u,u*u, (A@u[:,:,None])[:,:,0]/3,(d==0).astype(float)]
 C=[np.tile(I0,(n,1,1)),2*B]
 while len(C)<deg:C.append(3*B@C[-1]-C[-2])
 if mode>=1:
  C.append(diag(u))
  C.append(B*u[:,:,None]);C.append(B*u[:,None,:])
  C.append((B@B)*u[:,None,:]);C.append(B@(B*u[:,None,:]).transpose(0,2,1))
 if mode>=2:
  C.append(diag((A@u[:,:,None])[:,:,0])/3)
  C.append(diag(u*u))
  C.append(outer(u,u)*.1)
  C.append((A@A)*(A==0)*(A@A-1)*.07)
  C.append((A@A@A)*A*.03)
  C.append((A@A@A)*(A==0)*(A@A)*.01)
 if mode>=3:
  AA=A@A
  az=AA@A
  p=(AA-2*I0)*(1-I0)
  y=np.sum((p>2)*p,axis=1)
  o=(A@u[:,:,None])[:,:,0]/3
  q=(A@(u*u)[:,:,None])[:,:,0]/3
  X.extend((o*u,q,y*.05,(u**3)*.65))
  C.extend([B*o[:,None,:],B*o[:,:,None],diag(q),diag(u*o),diag(y*.05),B*outer(u,u),diag(u**3)*.65,
       B@(B*u[:,None,:]),(B@B)*u[:,:,None],
       p*(A==0)*np.maximum(0,p-2)*.05,((az-A*12)*A)*.15,
       ((az-A*12)*A)@B*.15,((az-A*12)*A)*u[:,None,:]*.1,
       B*outer(u**2,np.ones_like(d)),B*outer(np.ones_like(d),u**2),
       B@((B@B)*u[:,:,None]),(B*outer(np.ones_like(d),u))@(B@B)])
 if mode>=4:
  H=B@B
  norm=np.ones_like(d)
  for T in (B,H,C[2],C[3]):
   po=T*T
   C.extend([T*outer(norm,o),T*outer(o,norm),T*outer(u,u),po,po@B,B@po])
   X.append(np.diagonal(T,axis1=-2,axis2=-1).copy())
 C=np.stack(C,1)
 C-=C.mean(2,keepdims=True)
 return np.stack(X,1),C
def train(A,name,K=6,deg=4,mode=1,w=.45,iters=100,bins=32,quant=0):
 X,C=polyfeatures(A,deg,mode)
 r,d=X.shape[1],C.shape[1]
 n=len(A)
 X=X.reshape(n,r,N)
 s=domains(A)
 a=np.argsort(s.ravel()); idx=np.argsort(a)
 z=np.cumsum([0]+[int((s==j).sum()) for j in range(8)])
 nodes=[]
 for j in range(8):
  t=space(j,bins)
  nodes.append(np.ascontiguousarray(np.c_[-fe(t,j,w),2*legs(t,K)[:,1:]].T))
 def eval(x,mu=0.,full=False):
  x=x.reshape(K,r+d)
  U0=np.einsum('ki,pij->pkj',x[:,:r],X)
  V=(x[:,r:]@C.reshape(n,d,-1)).reshape(n,K,N,N)
  Z=(V.transpose(0,1,3,2)@V)+U0[:,:,:,None]*U0[:,:,None,:]
  W=np.ascontiguousarray(Z[:,:,I,J].transpose(0,2,1).reshape(n*253,K)[a])
  val=np.empty(len(a));gt=np.empty_like(W)
  for j,(l,h) in enumerate(zip(z,z[1:])):
   Q=nodes[j]; R=W[l:h]@Q[1:]+Q[0]
   if mu>0:
    t=R.max(1); R-=t[:,None];R/=mu
    np.exp(R,out=R); rsum=R.sum(1)
    val[l:h]=t+np.log(rsum)*mu
    gt[l:h]=(R@Q[1:].T)/rsum[:,None]
   else:val[l:h]=R.max(1)
  scores=np.trace(Z,axis1=2,axis2=3).sum(1)+val[idx].reshape(n,253).sum(1)+U
  if full:return -scores,Z
  G=np.zeros_like(Z);G[:,:,range(N),range(N)]=2.
  G[:,:,I,J]=G[:,:,J,I]=gt[idx].reshape(n,253,K).transpose(0,2,1)
  if quant>0:
   rval=(scores-scores.max())/quant;zeta=np.exp(rval)
   G*=zeta[:,None,None,None]/zeta.mean()
   obj=scores.max()+quant*np.log(zeta.mean())
  else:obj=scores.mean()
  grad=np.c_[np.einsum('pkj,prj->kr',(U0[:,:,None,:]@G).squeeze(2),X),(V@G).reshape(n,K,-1).reshape(n,K,-1).__matmul__(C.reshape(n,d,-1).transpose(0,2,1)).sum(0)]
  return obj,grad.ravel()/n
 x=np.zeros((K,r+d));x[:,0]=np.sqrt([.605,.397,.23,.118,.049,.014,.002,.001][:K])/np.sqrt(2)
 x[:,r:]=np.random.default_rng(42).standard_normal((K,d))*.001;x[0,r:r+2]=.12,-.115
 scale=np.ones_like(x)
 scale[:,0]=.05;scale[:,1:r]=.025;scale[:,r:]=.30
 scale[:,r+2:r+deg]=.18
 source=os.environ.get('WARM')
 if source:
  D0=np.load(source+'.npz');r0=int(D0['r']);x0=D0['x'];k0=len(x0)
  x[:k0,:r0]=x0[:,:r0];x[:k0,r:r+x0.shape[1]-r0]=x0[:,r0:]
  if k0<K:x[k0:]*=.2
 state=(x/scale).ravel()
 tic=time.time()
 for mu in [.001,.00025,.00006,.000015]:
  def f(y):
   v,g=eval(y*scale.ravel(),mu)
   return v,g*scale.ravel()
  res=minimize(f,state,jac=True,method='L-BFGS-B',options=dict(maxiter=iters,maxcor=24,ftol=1.e-11,gtol=1.e-9))
  state=res.x
  x=(state*scale.ravel()).reshape(x.shape)
  scores,_=eval(x,full=True)
  print(name,mu,round(time.time()-tic,2),res.nit,round(scores.mean(),4),np.percentile(scores,[0,20,50,80,100]).round(4),flush=True)
  np.savez(name+'.npz',x=x,r=r,mode=mode,deg=deg,w=w)
if __name__=='__main__':
 A=data(40)
 train(A[:20],'f0',mode=0,iters=130)
 train(A[:20],'f1',mode=2,iters=270)
