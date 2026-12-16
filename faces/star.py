"""Numerical pilot: a single unlabelled star of the hull triangulation, with ring Fourier modes."""
import numpy as np
from faceLP import grid,legs,U
import faceLP,dense,sys,time,clarabel as cl,scipy.sparse as sp
faceLP.b=.81
faceLP.c=.81
ch=np.polynomial.chebyshev.chebvander
def solve(d,q=3,L=12,na=.541,n=18):
 m=22-d; f=d//2
 T=grid(n)
 tri=np.vstack([np.roll(T,i,axis=1) for i in range(3)])
 t,u,v=tri.T
 ang=np.arccos((t-u*v)/np.sqrt((1-u*u)*(1-v*v)))
 delta=np.sqrt(1-t*t-u*u-v*v+2*t*u*v)
 F=lambda u:ch((u-.56)/.26,q)
 corr=(F(u)*(1+u-t-v)[:,None]+F(v)*(1+v-t-u)[:,None])/delta[:,None]
 G=-F(np.linspace(.312,.81,161))
 # Variables: value, per type min constants (0=star,1=PB,2=AB,3=BB,4+=AA), angle multiplier, correction. 3x3 psd P A B each harmonic, extra Fourier A, residual B.
 nfree=1+(3+f)+1+(q+1)
 nv=nfree+L*(6+f+1)
 cnt=[d,m,d*m,m*(m-1)//2]+[d//2 if i*2==d else d for i in range(2,f+1)]
 one=np.eye(nv); tail=one[nfree:nfree+6*L].reshape(L,6,nv); z=one[nfree+6*L:].reshape(L,f+1,nv)
 PA=tail[:,1]/np.sqrt(2*d); PB=tail[:,3]/np.sqrt(2*m); AB=tail[:,4]/np.sqrt(2*d*m)
 BB=(tail[:,5]-z[:,-1]) / m
 mul=np.array([1 if i*2==d else 2 for i in range(1,f+1)])
 AA=lambda k:(tail[:,2]+np.einsum('k,lkj->lj',mul*np.cos(np.arange(1,f+1)*2*k*np.pi/d),z[:,:f]))/d
 tr=tail[:,0]+tail[:,2]+tail[:,5]+z[:,f]*(m-1)+np.einsum('k,lkj->lj',mul,z[:,:f])
 obj=one[0]-np.array(cnt)@one[1:1+len(cnt)]+tr.sum(0)
 linear=np.r_[one[1:nfree]];base=nfree-q-2
 Lg=lambda t:legs(t,L)[:,1:]
 E=lambda t:(2-2*t)**(-.5)
 A0=one[1]+(2*np.pi/d-ang)[:,None]*one[base]+corr@one[base+1:nfree]+(Lg(u)+Lg(v))@PA+2*Lg(t)@AA(1)
 B0=E(t)+.5*(E(u)+E(v))
 A=[A0];B=[B0];sizes=[len(B0)]
 for i,mat in enumerate([PB,AB,BB]+[AA(k) for k in range(2,f+1)]):
  t0=np.linspace(-1,na if i==0 else .81,1301)
  A.append(one[2+i]+2*Lg(t0)@mat)
  B.append(E(t0));sizes.append(len(t0))
 A.append(G@one[base+1:nfree]);B.append(np.zeros(len(G)));sizes.append(len(G))
 A.append(obj[None,:]);B.append(np.zeros(1));sizes.append(1)
 A=np.vstack(A);B=np.concatenate(B)
 idx=np.cumsum([0]+sizes);s=np.unique(np.r_[np.arange(len(A0))[::max(len(A0)//1350,1)],np.arange(len(A0),len(A)-1,12),np.arange(len(A)-165,len(A))])
 t0=time.time()
 for it in range(27):
  G=sp.vstack([sp.csc_matrix(A[s]),-sp.eye(nv,format='csc')[nfree:]],format='csc')
  rhs=np.r_[B[s],np.zeros(nv-nfree)]
  cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
  cones=[cl.NonnegativeConeT(len(s))]+[cl.PSDTriangleConeT(3)]*L+[cl.NonnegativeConeT((f+1)*L)]
  res=cl.DefaultSolver(sp.csc_matrix((nv,nv)),-one[0],G,rhs,cones,cfg).solve()
  x=np.array(res.x);bd=-res.obj_val_dual;err=res.status
  val=B-A@x
  loss=sum(min(0,np.min(val[l:h]))*cnt[i] for i,(l,h) in enumerate(zip(idx,idx[1:])) if i<len(cnt))
  print(d,it,len(s),x[0]-U,bd-U,loss,err,round(time.time()-t0,1),flush=True)
  if abs(loss)<.00001:break
  news=[]
  for l,h in zip(idx,idx[1:]):
   v=val[l:h]
   news.extend(l+np.argsort(v)[:min(120 if l==0 else 8,(v<-1.e-9).sum())])
  s=np.unique(np.r_[s,np.array(news,dtype=int)])
 np.savez('star%d_%d.npz'%(d,L),d=d,L=L,q=q,na=na,x=x)
if __name__=='__main__':solve(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),n=int(sys.argv[4]))
