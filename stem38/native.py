"""Numerical objective accelerator. Only the baseline interval verifier makes decisions."""
from crownspeed import *
lib=ct.CDLL('./libschur.so')
native=lib.opt_eval
native.argtypes=[ptr,ptr,ptr,ptr,ct.c_int,ptr,ct.c_int,ct.c_double,ct.c_double,ptr,ptr];native.restype=ct.c_double
def ref_call(V,u,mat,q,mu0,temp):
    gf=np.empty(len(u)-1008+882);out=ct.c_double()
    val,direction=shifted(u[-1008:],temp)
    uv=np.r_[u[:-1008],val.ravel()]
    v=evf(V.ctypes.data,uv.ctypes.data,gf.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu0,ct.byref(out))
    return v,np.r_[gf[:-882],chain(u[-1008:],gf[-882:],direction)]
def refine(c,x,nstep=4,skip=0):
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
       raw,_,M,vv,cost=c.scan(x,n)
       return raw,M,vv,cost
    if px:
       x=np.load(px);x=upgrade(x) if len(x)==piv+1598+653 else x
       sched=sched[int(os.getenv("SKIP",2)):]
    for it,(n,mu0,temp,ni) in enumerate(sched[skip:nstep]):
       r0,M,vv,cost=sample(n)
       good=np.argpartition(vv,38,axis=1)[:,:38]
       local=vv<=minimum_filter(vv.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
       loc=np.argpartition(vv+1.e5*(~local),15,axis=1)[:,:15]
       base0=np.tile(sub(3),(42,1,1))
       Q=np.concatenate([sub(n)[good],sub(n)[loc],base0],axis=1)
       Q=lim[s.D,0][:,None,:]+Q*np.diff(lim,axis=1)[s.D,0][:,None,:]
       from physical import cap
       Q=cap(Q)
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
       gf=np.empty_like(x);trace=np.empty(3)
       assert len(x)==3871 and jac.flags.c_contiguous
       def call(u):
          return native(V.ctypes.data,u.ctypes.data,gf.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu0,temp,jac.ctypes.data,trace.ctypes.data)
       def obj(xx):
          u=xx*scale;v=call(u)
          gf[piv:piv+23]-=2*np.pi
          return -v+2*np.pi*u[piv:piv+23].sum(), -gf*scale
       if os.getenv('CHECK'):
          t=time.process_time()
          a,b=ref_call(V,x,mat,q,mu0,temp)
          for _ in range(10):a,b=ref_call(V,x,mat,q,mu0,temp)
          t0=time.process_time();v=call(x)
          for _ in range(10):v=call(x)
          assert abs(a-v)<1.e-7 and np.max(np.abs(b-gf))<.0002,(a,v,np.max(np.abs(b-gf)),np.argmax(abs(b-gf)))
          print('match',it,abs(a-v),np.max(abs(b-gf)),trace,round(t0-t,4),round(time.process_time()-t0,4),flush=True)
       xi,cn,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('ITS',1))),m=int(os.getenv("HIST",12)),bounds=bounds,factr=1e5,pgtol=1.e-10)
       x=xi*scale
    return x
if __name__=='__main__':
    os.environ.update(dict(H='52',B='22',G='85',ITS='.7',CHECK='1'))
    name=sys.argv[1]
    X=np.fromfile(f"mtree/{name}/root","<i4").reshape((63,2));x=np.load(f"mtree/{name}/n.npy");c=Quick(X)
    y=refine(c,x,5)
    print(c.scan(y,29)[0],time.process_time())
