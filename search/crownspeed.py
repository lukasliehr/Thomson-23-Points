"""Numerical fitting adapted to evaluate the full metric with bounded temporary memory."""
from mtree import *
from gtest import H,C,Le
import metricbase as opt
class Quick(Cube):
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
    def byaxis(t,k):
      sh=[42,1,1,1];sh[k+1]=n;return t.reshape(sh)
    tt=[byaxis(t[s.D[:,j]],j) for j in range(3)]
    u,v,w=tt
    d=np.sqrt(1-u*u-v*v-w*w+2*u*v*w)
    val=np.zeros_like(d)
    R=[]
    dx=[tt[j]-mu[:,j,None,None,None] for j in range(3)]
    for j in range(3):
       u,v,w=tt[j:]+tt[:j];r=(1+u-v-w)/d
       yy=np.clip((.69-u)/.24,0.,1.);yy=yy*yy*(3-2*yy)
       p=(v+w)/np.sqrt(2+2*u)
       a0=m[:,j,29,None,None,None];b0=m[:,j,30,None,None,None];c0=m[:,j,31,None,None,None]
       a=np.arctan2(d,u-v*w)
       val+=byaxis(c[:,j],j)+m[:,j,0,None,None,None]*a
       val+=r*(byaxis(q[:,j],j)+byaxis(z[:,j],j)/(1+10*np.abs(r)))
       val+=yy*(a0*(p-.75)-.5*c0)+(1-yy)*b0*(d/np.sqrt(1-u*u)-.6)
       a-=alpha[:,j,None,None,None];a+=corr[F[:,j],None,None,None]
       for k in range(3):a-=G[:,j,k,None,None,None]*dx[k]
       R.append(a)
    for j in range(3):
       for k in range(j+1):
         val-=(.5 if k==j else 1.)*bb[:,j,k,None,None,None]*dx[j]*dx[k]
         val-=(1. if k==j else 2.)*W[:,j,k,None,None,None]*R[j]*R[k]
    vv=val.reshape(42,-1)
    h=np.zeros((190,3));h[s.opp>=0]=y[4721:].reshape(63,3)[s.opp[s.opp>=0]]
    coeff=np.c_[np.ones(190),Z[s.R],h]
    cost=np.einsum('ijkl,il->ijk',pair,coeff)
    raw=vv.min(1).sum()+cost.min((1,2)).sum()-U-y[:3312]@y[:3312]-2*np.pi*y[3312:3335].sum()
    goal=vv.min(1)-23*np.pi/63*y[3312:3335][s.F].sum(1)
    return raw,goal,np.c_[M,fix],vv,cost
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
       raw,_,M,vv,cost=c.scan(x,n)
       return raw,M,vv,cost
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
def classify(c,x,force=True,n=37):
    y=expand(x[:-1008])
    raw,goal,*_=c.scan(x,n)
    fix,coeff=decode(x)
    arr=np.r_[y[:3312]*2**25,y[3312:]*2**28,goal*2**28]
    assert abs(arr).max()<2**31
    w=np.rint(arr).astype('<i4')
    ret=verify_cov(c.X,w,coeff) if raw>0 or force else (0,np.zeros(5))
    return raw,w,coeff,ret
if __name__=='__main__':
    os.environ.update(dict(H='55',B='22',G='85',ITS='.85'))
    tag=sys.argv[1]
    X=np.fromfile(f'mtree/{tag}/root','<i4').reshape(63,2)
    x=np.load(f'mtree/{tag}/n.npy')
    c=Quick(X)
    import metricprice as orig
    for func in [classify,orig.classify]:
       t=time.process_time()
       raw,_,_,_=func(c,x,False,37)
       print('classify',func,raw,round(time.process_time()-t,3),flush=True)
    for func in [refine,opt.refine]:
       t=time.process_time()
       y=func(c,x,4)
       print('refine',func,round(time.process_time()-t,3),classify(c,y,False,35)[0],flush=True)
