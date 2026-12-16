from degree import *
from scipy.optimize import linprog
import warnings
warnings.filterwarnings('ignore',message='Unrecognized options detected:')
def sample(n,lam=0):
 t=space(n);u,v,w=[np.roll(t,i,axis=1) for i in range(3)]
 ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
 J=(1+u-v-w)/np.sqrt(1-(t*t).sum(1)+2*t.prod(1))[:,None]
 a=(.808-t)/.4958
 h=np.stack([a*a,a**4]+[np.maximum(0,(k-t)/(k-.3122))**2 for k in (.47,.51,.56,.63)],-1)
 H=J[...,None]*h
 H=np.concatenate([H,H/(1+10*np.abs(J[...,None]))],-1)
 return t,ang,H
def test(n,L,lo,flag,pairs=False):
 t,ang,H=sample(n)
 rho=legs(np.array(.68),L)[0,1:]
 d=np.arange(4,9)
 # terms: c_l, u_lk, nonedge prices m,c,a, lambda, offsets, H
 # u*(A+sigma I)^2, with trace sum(sigma^2 + d), pair c+2sigma
 cls=np.array(list(it.combinations_with_replacement(range(5),3)))
 counts=np.eye(5)[cls].sum(1); cc=cls
 sigs=[]
 if flag:
  for k in range(min(L,7)):
   for j in np.linspace(-1.,1.,7)*.4:
    s=((j-rho[k])*d if flag==1 else np.full(5,5.5*(j-rho[k])))
    sigs.append((k,s))
 if sigs: k,S=zip(*sigs);S=np.array(S);k=np.array(k)
 else:k,S=np.array([],int),np.empty((0,5))
 ce,rep=census()
 W=15 if pairs else 1
 hidx=np.zeros((5,5),int)
 if pairs:
  for i,(p,q) in enumerate(it.combinations_with_replacement(range(5),2)):hidx[p,q]=hidx[q,p]=i
 hh=hidx[np.roll(cls,1,1),np.roll(cls,2,1)]
 N=1+L+len(k)+3+10+W*12
 vec=np.eye(N); obj=vec[0]
 c=vec[1:1+L];u=vec[1+L:1+L+len(k)]
 m,cm,am=vec[1+L+len(k):1+L+len(k)+3]
 l0=1+L+len(k)+3;lam=vec[l0:l0+5]; off=vec[l0+5:l0+10]; bH=vec[l0+10:].reshape(W,12,N)
 trace=(S*S+d[None,:]).T@u
 cg=d*(d-3)//2
 A1=obj+11.5*c.sum(0)+ce@trace-190*m-(ce@cg)[:,None]*cm-63*am+2*np.pi*ce@lam-(ce*d)@off
 # nonedge constraints c=0,1,2...8; a=0,1,...,c-1
 non=[]
 for j in (0,1,2,3,8):
  for a in ((0,) if j<2 else sorted(set([0,1,j-1]))):
    lb=2*j*.3122**2/(1+(j-1)*.808)-1
    ub=.105 if j==0 else .46 if not a else .5264
    z=np.linspace(lb,ub,1601)
    polys=legs(z,L)[:,1:]
    non.append((polys@c+2*j*polys[:,k]@u+m+j*cm+a*am,(2-2*z)**-.5))
 A0=np.vstack([q[0] for q in non]);fp=np.concatenate([q[1] for q in non])
 # face matrix contraction
 M=np.c_[ang,np.ones_like(ang),H.reshape(len(t),-1),legs(t,L)[...,1:].reshape(len(t),-1)]
 opt=np.zeros((len(cc),M.shape[1],N))
 opt[:,:3]=-lam[cls]
 opt[:,3:6]=off[cls]
 opt[:,6:42]=bH[hh].reshape(len(cc),36,N)
 edgecost=2*c[None,:]*0
 legcoef=np.empty((5,5,L,N))
 for i,j in it.product(range(5),repeat=2):
  legcoef[i,j]=c*.5
  for s,a,b in zip(k,S,u):legcoef[i,j,s]+=(2+a[i]+a[j])*b
 opt[:,42:]=legcoef[np.roll(cls,1,1),np.roll(cls,2,1)].reshape(len(cc),3*L,N)
 fc=.5*((2-2*t)**-.5).sum(1)
 init=np.arange(0,len(t),max(1,len(t)//18))
 loc=[init for _ in cls]
 bound=[(None,None)]+[(0,None)]*(L+len(k))+[(None,None)]*13+[(0,1.)]*(W*12)
 def solve(req,tag):
  nonlocal loc
  indices=list(range(0,len(A0),200))
  sub=ce[req]
  for i in range(65):
   a=np.vstack([A0[indices],A1[req]]+[M[p]@opt[j] for j,p in enumerate(loc)])
   f=np.concatenate([fp[indices],np.zeros(req.sum())]+[fc[p] for p in loc])
   r=linprog(-obj,A_ub=csc_matrix(a),b_ub=f,bounds=bound,options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9,'threads':1})
   assert r.success,r.message
   X=r.x
   sl=fp-A0@X
   for a in range(0,len(sl),1601):
    indices=np.union1d(indices,a+np.argsort(sl[a:a+1601])[:5])
   Y=opt@X
   margin=fc[:,None]-M@Y.T
   worst=margin.min(0)
   if i%5==0:print('step',i,(len(f),len(t)),round(X[0]-U,7),round(worst.min(),8),round(sl.min(),8),flush=True)
   if min(sl.min(),worst.min())>=-1e-8: break
   for j in np.flatnonzero(worst<-1e-8):
    idx=np.argpartition(margin[:,j],4)[:4]
    loc[j]=np.union1d(loc[j],idx)
  gap=(X[0]-U)-A1@X
  print('gap',X[0]-U,'coverage',rep[gap>.005].sum(),'max defects left',np.max(ce[gap<=.005],0),'worst patterns',sub[np.argsort(gap[req])[:2]].tolist(),'parameters',np.round(np.r_[c@X,m@X,cm@X,am@X,lam@X,off@X],6),'u',[(int(a+1),round(float(b[0]),2),round(float(y),7))for a,b,y in zip(k,S,u@X) if y>1e-8],flush=True)
  np.savez(f'{lo}_{tag}.npz',X=X,L=L,k=k,S=S,ce=ce,rep=rep,gap=gap,cls=cls,Y=Y,flag=flag)
  return gap
 return solve
if __name__=='__main__':
 n,L,flag,p=map(int,sys.argv[1:5]);tag=sys.argv[5]
 C,R=census();solve=test(n,L,tag,flag,p)
 for s in sys.argv[6:]:
  m=C@dict(b=[1,0,0,1,2],a=[1,0,0,0,0],h=[0,0,0,1,2],c=[1,0,0,0,1],e=[0,0,0,0,1])[s[0]]
  solve(m>=int(s[1:]),s)
