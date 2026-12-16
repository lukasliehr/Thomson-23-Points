"""Numerical active sets for the original metric certificate."""
from native import *
grid=lib.grid3
grid.argtypes=[ptr,ptr,ct.c_int,ptr];grid.restype=None
class Rapid(Quick):
 def scan(self,x,n):
    s=self.s;lim=self.lim;pair=self.pair
    y=expand(x[:-1008])
    fix,(_,L,h,W)=shifted(x[-1008:])
    hh=2*h.transpose(0,2,1)@W@h
    form=fix[:,6:12]-hh[:,q1,q2]
    bb=np.zeros((42,3,3));bb[:,q1,q2]=form;bb[:,q2,q1]=form
    G=h+jac
    M,Z=s.coeff(y);m=M[:,1:].reshape(42,3,32)
    t=np.linspace(*lim.T,n).T
    h0=H(t);B=C(t)
    c=np.einsum('fmj,fmij->fmi',m[:,:,1:7],-Le(t,6)[s.D,: ,1:])+ .5*(2-2*t[s.D])**-.5
    c+=np.einsum('fmj,fmij->fmi',m[:,:,19:29],B[s.D])
    q=-np.einsum('fmj,fmij->fmi',m[:,:,7:13],h0[s.D])
    z=-np.einsum('fmj,fmij->fmi',m[:,:,13:19],h0[s.D])
    tt=t[s.D];dx=tt-mu[:,:,None]
    yy=np.clip((.69-tt)/.24,0.,1.);yy=yy*yy*(3-2*yy)
    pa=yy*m[:,:,29,None];pb=(1-yy)*m[:,:,30,None]
    c-=.75*pa+.6*pb+.5*yy*m[:,:,31,None]
    pa/=np.sqrt(2+2*tt);pb/=np.sqrt(1-tt*tt)
    T0=np.ascontiguousarray(np.stack([tt,dx,c,pa,pb,q,z],axis=-1))
    coef=np.ascontiguousarray(np.c_[m[:,:,0],G.reshape(42,-1),alpha-corr[F],W.reshape(42,-1),bb.reshape(42,-1)])
    assert coef.shape==(42,33)
    vv=np.empty((42,n**3))
    grid(coef.ctypes.data,T0.ctypes.data,n,vv.ctypes.data)
    h=np.zeros((190,3));h[s.opp>=0]=y[4721:].reshape(63,3)[s.opp[s.opp>=0]]
    coeff=np.c_[np.ones(190),Z[s.R],h]
    cost=np.einsum('ijkl,il->ijk',pair,coeff)
    raw=vv.min(1).sum()+cost.min((1,2)).sum()-U-y[:3312]@y[:3312]-2*np.pi*y[3312:3335].sum()
    goal=vv.min(1)-23*np.pi/63*y[3312:3335][s.F].sum(1)
    return raw,goal,np.c_[M,fix],vv,cost
def profile(c,x):
    n=21
    s=c.s
    vv=c.scan(x,n)[3]
    u=np.zeros((63,n))
    for k in range(3):np.add.at(u,s.D[:,k],vv.reshape(42,n,n,n).min(tuple(z+1 for z in range(3) if z!=k)))
    u-=u.min(1,keepdims=True)
    cuts0=[]
    for e,r in enumerate(u):
      t=np.linspace(*c.X[e],n)
      for j in range(2,n-2):
        if min(t[j]-t[0],t[-1]-t[j])<25:continue
        score=r[j]-4*max(min(r[:j]),min(r[j+1:]))
        cuts0.append((score,e,int(round(t[j]))))
    chosen={}
    for score,e,m in sorted(cuts0,reverse=True):
      if e not in chosen:chosen[e]=(m,score)
    return chosen
def frozen(c,x,nstep=4,ratio=.7):
    X=c.X
    s=c.s;lim=c.lim
    active=None
    pair=c.pair.reshape(190,800,10)
    V=s.ids;gf=np.empty(len(x)-1008);out=ct.c_double()
    scale,bounds=c.scale,c.bounds.copy()
    sched=[(13,.000055,185),(16,.000019,225),(20,.000007,275),(23,.0000024,355),(27,.0000012,445)]
    fix=shifted(x[-1008:])[0]
    v=x[:-1008].copy()
    for it,(n,mu0,ni) in enumerate(sched[:nstep]):
       r0,_,M,vv,cost=c.scan(np.r_[v,x[-1008:]],n)
       good=np.argpartition(vv,38,axis=1)[:,:38]
       local=vv<=minimum_filter(vv.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
       loc=np.argpartition(vv+1.e5*(~local),15,axis=1)[:,:15]
       base0=np.tile(sub(3),(42,1,1))
       Q=np.concatenate([sub(n)[good],sub(n)[loc],base0],axis=1)
       Q=lim[s.D,0][:,None,:]+Q*np.diff(lim,axis=1)[s.D,0][:,None,:]
       keep=compact(Q.reshape(-1,3)).reshape(42,-1,97)
       keep[:,:,0]+=np.einsum('ijk,ik->ij',features2(Q),fix)
       if active is not None:
         val=np.einsum('ijk,ik->ij',active,M[:,:97])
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
          val=evj(V.ctypes.data,u.ctypes.data,gf.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu0,ct.byref(out))
          gf[piv:piv+23]-=2*np.pi
          return -val+2*np.pi*u[piv:piv+23].sum(), -gf*scale
       xi,cn,info=fmin_l_bfgs_b(obj,v/scale,maxiter=int(ni*ratio),m=8,bounds=bounds,factr=1e5,pgtol=1.e-10)
       v=xi*scale
    return np.r_[v,x[-1008:]]
if __name__=='__main__':
    os.environ.update(dict(H='52',B='22',G='85',ITS='.70'))
    tag=sys.argv[1]
    X=np.fromfile(f"mtree/{tag}/root","<i4").reshape((63,2))
    x=np.load(f"mtree/{tag}/n.npy")
    for n in (17,24,31,37):
        c=Quick(X);q=Rapid(X)
        st=time.process_time();r=c.scan(x,n);s=time.process_time();Y=q.scan(x,n);t=time.process_time()
        print('scan',n,r[0]-Y[0],np.max(abs(r[3]-Y[3])),round(s-st,4),round(t-s,4),flush=True)
    for op in (frozen,refine):
        st=time.process_time()
        y=op(q,x,4)
        print('refined',op.__name__,q.scan(y,35)[0],round(time.process_time()-st,3),flush=True)
