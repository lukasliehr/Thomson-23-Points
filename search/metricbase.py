"""Numerical 63-edge quadratic transfer test with exact angle closure row bound."""
from measure import *
from gtest import *
fids=F;eids=D
dgs=A.sum(1)
mu=center[D]
def angles(x):
 y,z=np.roll(x,-1,axis=-1),np.roll(x,1,axis=-1)
 h=np.sqrt(1-x*x-y*y-z*z+2*x*y*z)
 return np.arctan2(h,x-y*z)
alpha=angles(mu)
corr=(np.bincount(F.ravel(),weights=alpha.ravel())-2*np.pi)/dgs
def gradients(x):
 y,z=np.roll(x,-1,axis=-1),np.roll(x,1,axis=-1)
 h=np.sqrt(1-x*x-y*y-z*z+2*x*y*z)
 G=np.empty((42,3,3))
 ids=np.arange(3)
 G[:,ids,ids]=-1/h
 G[:,ids,(ids+1)%3]=(z-x*y)/((1-y*y)*h)
 G[:,ids,(ids+2)%3]=(y-x*z)/((1-z*z)*h)
 return G
jac=gradients(mu)
AA=np.zeros((23,63))
for i in range(3):np.add.at(AA,(F[:,i,None],D),jac[:,i])
q1=np.r_[0,1,2,0,1,0];q2=np.r_[0,1,2,1,2,2]
left,right=D[:,q1],D[:,q2]
idx=np.ravel_multi_index((left,right),(63,63)).ravel()
left2,right2=left[:,3:],right[:,3:]
libfree=ct.CDLL('./learnfit.so');evf=libfree.evaluate
evf.argtypes=evj.argtypes;evf.restype=ct.c_double
index=(F[:,:,None]*63+D[:,None,:]).ravel()
nn=dgs[F]
im=(F[:,:,None]*23+F[:,None,:]).ravel()
def features2(Q):
 d=Q-mu[:,None,:]
 a=angles(Q)-alpha[:,None,:]+corr[F][:,None,:]
 r=a-np.einsum('ijk,imk->imj',jac,d)
 terms=2*r[:,:,:,None]*d[:,:,None,:]
 return np.concatenate([-r[:,:,q1]*r[:,:,q2]*np.array([1,1,1,2,2,2]),-.5*d[:,:,q1]*d[:,:,q2]*np.array([1,1,1,2,2,2]),terms.reshape(len(d),d.shape[1],9)],axis=2)
def shifted(x,temp=0.):
 L=x[:378].reshape(42,3,3)
 h=x[630:].reshape(42,3,3)
 A1=AA+np.bincount(index,weights=h.ravel(),minlength=23*63).reshape(23,63)
 B0=x[378:630].reshape(42,6)
 W=L@L.transpose(0,2,1)+np.eye(3)*.0001
 Wi=np.linalg.inv(W)
 H=np.bincount(im,weights=Wi.ravel(),minlength=529).reshape(23,23)
 K=np.linalg.solve(H,A1)
 Q=2*A1.T@K+np.bincount(idx,weights=B0.ravel(),minlength=3969).reshape(63,63)+np.bincount((right2*63+left2).ravel(),weights=B0[:,3:].ravel(),minlength=3969).reshape(63,63)
 lam,U=np.linalg.eigh(Q)
 beta=lam[0]
 if temp>0:
    val=np.exp((beta-lam)/temp)
    beta-=temp*np.log(val.sum())
    P=(U*(val/val.sum()))@U.T
    KP=K@P
    H2=(KP@K.T).ravel()[im].reshape(42,3,3)
    z=np.r_[(2*Wi@H2@Wi).ravel(),(P[left,right]*np.array([1,1,1,2,2,2])).ravel(),(4*KP).ravel()[index]]
 else:z=None
 hh=2*h.transpose(0,2,1)@W@h
 cost=np.c_[W[:,q1,q2],B0+hh[:,q1,q2],(W@h).reshape(42,9)]
 cost[:,6:9]-=.5*beta
 return cost,(z,L,h,W)
def chain(x,G,aux):
 z,L,h,W=aux
 G=G.reshape(42,21)
 T=G[:,12:].reshape(42,3,3)
 def sym(Z):
    B=np.zeros((42,3,3));B[:,q1,q2]=Z*np.array([1,1,1,.5,.5,.5])
    B[:,q2,q1]=B[:,q1,q2]
    return B
 B=sym(G[:,6:12])
 Z=sym(G[:,:6])+2*h@B@h.transpose(0,2,1)
 R=.5*T@h.transpose(0,2,1);Z+=R+R.transpose(0,2,1)
 hu=W@(T+4*h@B)
 g=np.r_[Z.ravel(),G[:,6:12].ravel(),hu.ravel()]
 g-=.5*G[:,6:9].sum()*z
 g[:378]=(2*g[:378].reshape(42,3,3)@L).ravel()
 return g
def more(x,Q):
    return np.einsum('ijk,ik->ij',features2(Q),shifted(x)[0])
def upgrade(x):
 p=x[-653:]
 L=np.eye(3)*np.sqrt(np.maximum(.001,nn*p[:23][F]-.0001))[:,:,None]
 return np.r_[x[:-653],L.ravel(),p[23:]]
def refine(c,x,nstep=4):
    X=c.X
    px=None
    tic=time.process_time();s=c.s;lim=c.lim
    active=None
    pair=c.pair.reshape(190,800,10)
    V=s.ids;gf=np.empty(len(x)-1008+882);out=ct.c_double()
    scale,bounds=c.scale,c.bounds.copy()
    hr=float(os.getenv('H',10));hr2=float(os.getenv('B',hr))
    scale=np.r_[scale,np.full(378,hr),np.full(252,hr2),np.full(378,float(os.getenv("G",25)))]
    bounds+= [(None,None)]*378+[(None,None)]*252+[(None,None)]*378
    sched=[(20,.000006,.001,480),(24,.0000024,.0005,570),(27,.0000012,.0002,650),(31,.00000065,.00008,900),(36,.0000004,.00004,1130),(42,.0000002,.00002,1330)]
    def sample(n):
       r0,goal,M,vv,cost=c.sample(expand(x[:-1008]),n)
       V0=lim[s.D,0][:,None,:]+sub(n)[None,:,:]*np.diff(lim,axis=1)[s.D,0][:,None,:]
       before=vv.min(1).sum()
       vv+=more(x[-1008:],V0)
       r0+=vv.min(1).sum()-before
       return r0,np.c_[M,shifted(x[-1008:])[0]],vv,cost
    if px:
       x=np.load(px);x=upgrade(x) if len(x)==piv+1598+653 else x
       sched=sched[int(os.getenv("SKIP",2)):]
    for it,(n,mu0,temp,ni) in enumerate(sched[:nstep]):
       r0,M,vv,cost=sample(n)
       good=np.argpartition(vv,38,axis=1)[:,:38]
       local=vv<=minimum_filter(vv.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
       loc=np.argpartition(vv+1.e5*(~local),15,axis=1)[:,:15]
       base0=np.tile(sub(3),(42,1,1))
       Q=np.concatenate([sub(n)[good],sub(n)[loc],base0],axis=1)
       Q=lim[s.D,0][:,None,:]+Q*np.diff(lim,axis=1)[s.D,0][:,None,:]
       keep=np.concatenate([compact(Q.reshape(-1,3)).reshape(42,-1,97),features2(Q)],axis=2)
       if active is not None:
         val=np.einsum('ijk,ik->ij',active,M)
         near=np.argpartition(val,32,axis=1)[:,:32]
         keep=np.concatenate([keep,active[np.arange(42)[:,None],near]],axis=1)
       active=np.ascontiguousarray(keep)
       mat=np.ascontiguousarray(active.transpose(0,2,1))
       index=np.argpartition(cost.reshape(190,-1),24,axis=1)[:,:24]
       edge=np.r_[np.linspace(0,399,12,dtype=int),np.linspace(400,799,12,dtype=int)]
       selected=np.c_[index,np.tile(edge,(190,1))]
       q=np.ascontiguousarray(pair[np.arange(190)[:,None],selected].transpose(0,2,1))
       def obj(xx):
          u=xx*scale
          val,direction=shifted(u[-1008:],temp)
          uv=np.r_[u[:-1008],val.ravel()]
          v=evf(V.ctypes.data,uv.ctypes.data,gf.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu0,ct.byref(out))
          gf[piv:piv+23]-=2*np.pi
          g=np.r_[gf[:-882],chain(u[-1008:],gf[-882:],direction)]
          return -v+2*np.pi*u[piv:piv+23].sum(), -g*scale
       if it==1 and os.getenv('CHECK'):
          t=x/scale;r=np.random.default_rng(42).standard_normal(len(t))*1.e-9
          print('probe',obj(t)[1]@r,.5*(obj(t+r)[0]-obj(t-r)[0]),flush=True)
       xi,cn,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('ITS',1))),m=14,bounds=bounds,factr=1e5,pgtol=1.e-10)
       x=xi*scale
       p=shifted(x[-1008:])[0]
    return x
