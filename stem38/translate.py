"""Numerical metric-center adjustment inside the original integer certificate family."""
from diagnose import *
import native as parent
libtr=ct.CDLL('./affine.so');tr=libtr.opt_eval
tr.argtypes=parent.native.argtypes+[ptr,ptr];tr.restype=ct.c_double
def affine_features(Q):
 d=Q-mu[:,None,:]
 a=angles(Q)-alpha[:,None,:]+corr[F][:,None,:]
 r=a-np.einsum('ijk,imk->imj',jac,d)
 terms=2*r[:,:,:,None]*d[:,:,None,:]
 return np.concatenate([-r[:,:,q1]*r[:,:,q2]*np.array([1,1,1,2,2,2]),-.5*d[:,:,q1]*d[:,:,q2]*np.array([1,1,1,2,2,2]),terms.reshape(len(d),d.shape[1],9),d,r,np.ones((42,len(d[0]),1))],axis=2)
def shifted_refine(c,x,nstep=5):
    tau0=center.copy()
    x=np.r_[x,np.zeros(63)]
    a0=alpha.copy()
    def sample(n):
       v=modify(x[:-63],tau0+x[-63:])
       raw,goal,M,vv,cost=c.scan(v,n)
       modify(v,tau0,hold=False)
       return raw,goal,M,vv,cost
    tic=time.process_time();s=c.s;lim=c.lim
    active=None
    pair=c.pair.reshape(190,800,10)
    V=s.ids
    scale,bounds=c.scale,c.bounds.copy()
    hr=float(os.getenv('H',52));hr2=float(os.getenv('B',22));zscale=float(os.getenv('DELTA',.15))
    scale=np.r_[scale,np.full(378,hr),np.full(252,hr2),np.full(378,float(os.getenv("G",85))),np.full(63,zscale)]
    bounds+= [(None,None)]*1008+[(max(-.09,.45-v)/zscale,min(.09,.815-v)/zscale) for v in tau0]
    sched=[(20,.000006,.001,480),(24,.0000024,.0005,570),(27,.0000012,.0002,650),(31,.00000065,.00008,900),(36,.0000004,.00004,1130),(42,.0000002,.00002,1330)]
    for it,(n,mu0,temp,ni) in enumerate(sched[:nstep]):
       r0,_,M,vv,cost=sample(n)
       good=np.argpartition(vv,38,axis=1)[:,:38]
       local=vv<=minimum_filter(vv.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
       loc=np.argpartition(vv+1.e5*(~local),15,axis=1)[:,:15]
       base0=np.tile(sub(3),(42,1,1))
       Q=np.concatenate([sub(n)[good],sub(n)[loc],base0],axis=1)
       Q=lim[s.D,0][:,None,:]+Q*np.diff(lim,axis=1)[s.D,0][:,None,:]
       from physical import cap
       Q=cap(Q)
       keep=np.concatenate([compact(Q.reshape(-1,3)).reshape(42,-1,97),affine_features(Q)],axis=2)
       if active is not None:keep=np.concatenate([keep,active[:,:32]],axis=1)
       active=np.ascontiguousarray(keep)
       mat=np.ascontiguousarray(active.transpose(0,2,1))
       index=np.argpartition(cost.reshape(190,-1),24,axis=1)[:,:24]
       edge=np.r_[np.linspace(0,399,12,dtype=int),np.linspace(400,799,12,dtype=int)]
       selected=np.c_[index,np.tile(edge,(190,1))]
       q=np.ascontiguousarray(pair[np.arange(190)[:,None],selected].transpose(0,2,1))
       gf=np.empty_like(x);trace=np.empty(3)
       def obj(xx):
           u=xx*scale
           v=tr(V.ctypes.data,u.ctypes.data,gf.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu0,temp,jac.ctypes.data,trace.ctypes.data,tau0.ctypes.data,a0.ctypes.data)
           gf[piv:piv+23]-=2*np.pi
           return -v+2*np.pi*u[piv:piv+23].sum(), -gf*scale
       if os.getenv("CHECK"):
           t=x/scale;r=np.random.default_rng(42).standard_normal(len(t))*1.e-9;r[-63:]*=30
           p,g=obj(t);print('grid',it,r0,trace[0]-2*np.pi*x[piv:piv+23].sum(),flush=True)
           print('probe',it,g@r,.5*(obj(t+r)[0]-obj(t-r)[0]),r0,float(np.max(abs(x[-63:]))),flush=True)
       xi,cn,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('ITS',.68))),m=12,bounds=bounds,factr=1e5,pgtol=1.e-10)
       x=xi*scale
    return modify(x[:-63],tau0+x[-63:])
def demo(tag,t):
 X,x,prior,seq=node(tag,t)
 c=Scanner(X)
 for op in [parent.refine,shifted_refine]:
    modify(x,prior,False)
    tick=time.process_time()
    y=op(c,x,5)
    raw,w,cov,ret=classify(c,y,False,41)
    print(tag,t,op.__name__,raw,ret[0],float(np.max(abs(center-prior))),round(time.process_time()-tick,2),flush=True)
if __name__=='__main__':
    os.environ.update(dict(H='52',B='22',G='85',ITS='.65'))
    for arg in sys.argv[1:]:demo(*arg.split(':'))
