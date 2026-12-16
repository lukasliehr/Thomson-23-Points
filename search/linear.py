"""Numerical proposal pricing. The verifier still checks every closed child independently."""
from tiers import *
from gtest import *
libscan=ct.CDLL('./libscanner.so')
scan=libscan.scan
scan.argtypes=[ct.c_int,ct.c_int,ptr,ptr,ptr];scan.restype=None
class Linear(Cube):
 def sample(self,y,n):
    s=self.s;lim=self.lim;pair=self.pair
    M,Z=s.coeff(y);m=M[:,1:].reshape(42,3,32)
    t=np.linspace(*lim.T,n).T
    h0=H(t);B=C(t)
    c=np.einsum('fmj,fmij->fmi',m[:,:,1:7],-Le(t,6)[s.D,: ,1:])+ .5*(2-2*t[s.D])**-.5
    c+=np.einsum('fmj,fmij->fmi',m[:,:,19:29],B[s.D])
    q=-np.einsum('fmj,fmij->fmi',m[:,:,7:13],h0[s.D])
    z=-np.einsum('fmj,fmij->fmi',m[:,:,13:19],h0[s.D])
    u=t[s.D];a0=m[:,:,29,None];b0=m[:,:,30,None];c0=m[:,:,31,None]
    yy=np.clip((.69-u)/.24,0.,1.);yy=yy*yy*(3-2*yy)
    c-=yy*(.75*a0+.5*c0)+(1.-yy)*.6*b0
    data=np.ascontiguousarray(np.stack([u,c,q,z,yy*a0/np.sqrt(2+2*u),(1.-yy)*b0/np.sqrt(1.-u*u)],axis=2))
    case=np.ascontiguousarray(np.c_[np.zeros((42,33)),m[:,:,0]])
    vv=np.empty((42,n**3));assert case.shape==(42,36)
    scan(n,int(os.getenv("MASK","1")),case.ctypes.data,data.ctypes.data,vv.ctypes.data)
    h=np.zeros((190,3));h[s.opp>=0]=y[4721:].reshape(63,3)[s.opp[s.opp>=0]]
    coeff=np.c_[np.ones(190),Z[s.R],h]
    cost=np.einsum('ijkl,il->ijk',pair,coeff)
    raw=vv.min(1).sum()+cost.min((1,2)).sum()-U-y[:3312]@y[:3312]-2*np.pi*y[3312:3335].sum()
    goal=vv.min(1)-23*np.pi/63*y[3312:3335][s.F].sum(1)
    return raw,goal,M,vv,cost
 def fit(self,w,steps=6,mode=0,show=False):
    st=time.process_time();s=self.s;lim=self.lim
    v=prep(s,w);x=reduce(v);active=None
    pair=self.pair.reshape(190,800,10)
    V=s.ids;gf=np.empty_like(x);out=ct.c_double()
    scale,bounds=self.scale,self.bounds
    sched=[(11,.000060,220),(14,.000024,250),(17,.000010,300),(19,.0000049,350),(21,.0000024,430),(24,.0000012,570),(27,.0000007,700)]
    if mode:sched=[(18,.000011,440),(20,.000005,470),(23,.0000024,590),(26,.00000135,660),(30,.00000070,920),(34,.0000004,1100)]
    for it,(n,mu,ni) in enumerate(sched[:steps]):
       r0,_,M,vv,cost=self.sample(expand(x),n)
       good=np.argpartition(vv,38,axis=1)[:,:38]
       local=vv<=minimum_filter(vv.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
       loc=np.argpartition(vv+1.e5*(~local),15,axis=1)[:,:15]
       base0=np.tile(sub(3),(42,1,1))
       Q=np.concatenate([sub(n)[good],sub(n)[loc],base0],axis=1)
       Q=lim[s.D,0][:,None,:]+Q*np.diff(lim,axis=1)[s.D,0][:,None,:]
       if int(os.environ.get("MASK",1)):
          d=1.-(Q*Q).sum(2)+2.*Q.prod(2)
          bad=.3439*d<1.3122*(1-Q).prod(2)-1.e-11
          best=Q[np.arange(42),np.argmin(np.take_along_axis(vv,good,axis=1),axis=1)]
          Q=np.where(bad[:,:,None],best[:,None,:],Q)
       keep=compact(Q.reshape(-1,3)).reshape(42,-1,97)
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
          v=evj(V.ctypes.data,u.ctypes.data,gf.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu,ct.byref(out))
          gf[piv:piv+23]-=2*np.pi
          return -v+2*np.pi*u[piv:piv+23].sum(), -gf*scale
       xi,c,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('ITS',1))),m=14,bounds=bounds,factr=1e5,pgtol=1.e-10)
       x=xi*scale
       if show:print('step',it,info['nit'],round(r0,7),round(-c,7),round(time.process_time()-st,3),flush=True)
    y=expand(x);raw,goal,*_=self.sample(y,33)
    arr=np.r_[y[:3312]*2**25,y[3312:]*2**28,goal*2**28]
    assert abs(arr).max()<2**31
    w=np.rint(arr).astype('<i4')
    return raw,w
