"""Numerical fitting only. Final acceptance requires the separate interval replay."""
import os,sys
from pathlib import Path
src=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(src/'search'))
from crownspeed import *
import replay
lib=ct.CDLL('./lift.so');evf=lib.evaluate
evf.argtypes=evj.argtypes;evf.restype=ct.c_double
def set_center(t):
    center[:]=np.rint(t*2**20)/2**20
    mu[:]=center[D]
    alpha[:]=angles(mu)
    corr[:]=(np.bincount(F.ravel(),weights=alpha.ravel())-2*np.pi)/dgs
    jac[:]=gradients(mu)
    AA.fill(0.)
    for i in range(3):np.add.at(AA,(F[:,i,None],D),jac[:,i])
    A2[:]=np.c_[AA,-AA]
count=126
mul=np.ones((42,6))
DD=np.c_[D,D+63]
A2=np.c_[AA,-AA]
e1,e2=np.triu_indices(6,1)
a1,a2=np.r_[np.arange(6),e1],np.r_[np.arange(6),e2]
l,r=DD[:,a1],DD[:,a2];coeff=np.r_[np.ones(6),np.full(15,2)]
ind_l=(l*count+r).ravel();ind_r=(l[:,6:]+count*r[:,6:]).ravel()
mult=mul[:,a1]*mul[:,a2]
ind=(F[:,:,None]*count+DD[:,None,:]).ravel()
ns=378+42*21+42*18
ss=float(os.getenv('SS',36));ii,jj=np.triu_indices(126,1);nC=len(ii);nnz=ns+nC
nres=42*45
def convert(x):
    L=x[-1008:-630];b=x[-630:-378].reshape(42,6);h=x[-378:].reshape(42,3,3)
    B=np.zeros((42,6,6))
    B[:,q1,q2]=b
    h1=np.concatenate([h,-h],axis=2)
    v,(_,LL,h,W)=shifted(x[-1008:]);hh=2*h.transpose(0,2,1)@W@h
    B[:,np.arange(3),np.arange(3)]-=(b+hh[:,q1,q2]-v[:,6:12])[:,:3]
    B[:,q2,q1]=B[:,q1,q2];B[:,3:,3:]=B[:,:3,:3];B[:,:3,3:]=-B[:,:3,:3]
    return np.r_[x[:-1008],L,B[:,a1,a2].ravel(),h1.ravel(),np.zeros(nC)]
def shifted2(x,temp=0.):
 L=x[:378].reshape(42,3,3)
 h=x[1260:ns].reshape(42,3,6)*mul[:,None,:]
 A1=A2+np.bincount(ind,weights=h.ravel(),minlength=23*count).reshape(23,count)
 B0=x[378:1260].reshape(42,21)*mult
 W=L@L.transpose(0,2,1)+np.eye(3)*.0001
 Wi=np.linalg.inv(W)
 H=np.bincount(im,weights=Wi.ravel(),minlength=529).reshape(23,23)
 K=np.linalg.solve(H,A1)
 Q=2*A1.T@K+np.bincount(ind_l,weights=B0.ravel(),minlength=count*count).reshape(count,count)+np.bincount(ind_r,weights=B0[:,6:].ravel(),minlength=count*count).reshape(count,count)
 Q[ii,jj]-=x[ns:];Q[jj,ii]-=x[ns:]
 lam,U=np.linalg.eigh(Q)
 beta=lam[0]
 if temp>0:
    val=np.exp((beta-lam)/temp)
    beta-=temp*np.log(val.sum())
    P=(U*(val/val.sum()))@U.T
    KP=K@P
    H2=(KP@K.T).ravel()[im].reshape(42,3,3)
    z=np.r_[(2*Wi@H2@Wi).ravel(),(P[l,r]*coeff).ravel(),(4*KP).ravel()[ind],-2*P[ii,jj]]
 else:z=None
 hh=2*h.transpose(0,2,1)@W@h
 cost=np.c_[W[:,q1,q2],B0+hh[:,a1,a2],(W@h).reshape(42,18)]
 cost[:,6:12]-=.5*beta*mul
 return cost,(z,L,h,W)
def chain2(x,G,aux):
 z,L,h,W=aux
 G=G.reshape(42,45)
 T=G[:,27:].reshape(42,3,6)
 B=np.zeros((42,6,6));B[:,a1,a2]=G[:,6:27]/coeff;B[:,a2,a1]=B[:,a1,a2]
 Z=np.zeros((42,3,3));Z[:,q1,q2]=G[:,:6]*np.array([1,1,1,.5,.5,.5]);Z[:,q2,q1]=Z[:,q1,q2];Z+=2*h@B@h.transpose(0,2,1)
 R=.5*T@h.transpose(0,2,1);Z+=R+R.transpose(0,2,1)
 hu=W@(T+4*h@B)
 g=np.r_[Z.ravel(),G[:,6:27].ravel(),hu.ravel(),np.zeros(nC)]
 g-=.5*(G[:,6:12]*mul).sum()*z
 g[:378]=(2*g[:378].reshape(42,3,3)@L).ravel()
 g[378:1260]*=mult.ravel();g[1260:ns].reshape(42,3,6)[:]*=mul[:,None,:]
 return g
def pos(d):return np.maximum(d,0.)
def features3(Q):
 d=Q-mu[:,None,:]
 a=angles(Q)-alpha[:,None,:]+corr[F][:,None,:]
 r=a-np.einsum('ijk,imk->imj',jac,d)
 d=np.concatenate([pos(d),pos(-d)],axis=2)*mul[:,None,:]
 terms=2*r[:,:,:,None]*d[:,:,None,:]
 return np.concatenate([-r[:,:,q1]*r[:,:,q2]*np.array([1,1,1,2,2,2]),-.5*d[:,:,a1]*d[:,:,a2]*coeff,terms.reshape(len(d),d.shape[1],18)],axis=2)
lib=ct.CDLL('./coneopt.so')
native=lib.opt_eval
native.argtypes=[ptr,ptr,ptr,ptr,ct.c_int,ptr,ct.c_int,ct.c_double,ct.c_double,ptr,ptr,ptr,ct.c_int];native.restype=ct.c_double
grid=lib.grid3
grid.argtypes=[ptr,ptr,ct.c_int,ptr];grid.restype=None
class Speed(Quick):
 def scan(self,x,n):
    s=self.s;lim=self.lim;pair=self.pair
    y=expand(x[:-nnz])
    fix,(_,L,h,W)=shifted2(x[-nnz:])
    hh=2*h.transpose(0,2,1)@W@h
    form=fix[:,6:27]-hh[:,a1,a2]
    bb=np.zeros((42,6,6));bb[:,a1,a2]=form;bb[:,a2,a1]=form
    G=h.copy();G[:,:,:3]+=jac;G[:,:,3:]-=jac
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
    coef=np.empty((42,8,33))
    for k in range(8):
        signs=(k>>np.arange(3))&1;ix=np.arange(3)+3*signs;t=1.-2.*signs
        bh=bb[:,ix[:,None],ix[None,:]]*t[:,None]*t[None,:]
        gb=G[:,:,ix]*t[None,None,:]
        coef[:,k]=np.c_[m[:,:,0],gb.reshape(42,-1),alpha-corr[F],W.reshape(42,-1),bh.reshape(42,-1)]
    vv=np.empty((42,n**3))
    grid(coef.ctypes.data,T0.ctypes.data,n,vv.ctypes.data)
    h=np.zeros((190,3));h[s.opp>=0]=y[4721:].reshape(63,3)[s.opp[s.opp>=0]]
    coeff=np.c_[np.ones(190),Z[s.R],h]
    cost=np.einsum('ijkl,il->ijk',pair,coeff)
    raw=vv.min(1).sum()+cost.min((1,2)).sum()-U-y[:3312]@y[:3312]-2*np.pi*y[3312:3335].sum()
    goal=vv.min(1)-23*np.pi/63*y[3312:3335][s.F].sum(1)
    return raw,goal,np.c_[M,fix],vv,cost
def refine(c,x,nstep=4):
    X=c.X
    tic=time.process_time();s=c.s;lim=c.lim
    active=None
    pair=c.pair.reshape(190,800,10)
    V=s.ids;gf=np.empty(len(x)-nnz+nres);out=ct.c_double()
    scale,bounds=c.scale,c.bounds.copy()
    hr=float(os.getenv("H",55));hr2=float(os.getenv("B",22))
    scale=np.r_[scale,np.full(378,hr),np.full(882,hr2),np.full(756,float(os.getenv("G",85)))]
    bounds+= [(None,None)]*378+[(None,None)]*882+[(None,None)]*756
    scale=np.r_[scale,np.full(nC,ss)];bounds+=[(0,None)]*nC
    sched=[(20,.000006,.001,480),(24,.0000024,.0005,570),(27,.0000012,.0002,650),(31,.00000065,.00008,900),(36,.0000004,.00004,1130),(42,.0000002,.00002,1330)]
    sched=eval_schedule(sched)
    def sample(n):
       raw,_,M,vv,cost=c.scan(x,n)
       return raw,M,vv,cost
    for it,(n,mu0,temp,ni) in enumerate(sched[:nstep]):
       r0,M,vv,cost=sample(n)
       good=np.argpartition(vv,38,axis=1)[:,:38]
       local=vv<=minimum_filter(vv.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
       loc=np.argpartition(vv+1.e5*(~local),15,axis=1)[:,:15]
       base0=np.tile(sub(3),(42,1,1))
       Q=np.concatenate([sub(n)[good],sub(n)[loc],base0],axis=1)
       Q=lim[s.D,0][:,None,:]+Q*np.diff(lim,axis=1)[s.D,0][:,None,:]
       keep=np.concatenate([compact(Q.reshape(-1,3)).reshape(42,-1,97),features3(Q)],axis=2)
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
       ids=np.ascontiguousarray(np.c_[ii,jj],dtype='i4')
       gf=np.empty_like(x);trace=np.empty(3)
       def obj(xx):
          u=xx*scale
          v=native(V.ctypes.data,u.ctypes.data,gf.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu0,temp,jac.ctypes.data,trace.ctypes.data,ids.ctypes.data,nC)
          gf[piv:piv+23]-=2*np.pi
          return -v+2*np.pi*u[piv:piv+23].sum(), -gf*scale
       if it==1 and os.getenv('CHECK'):
          t=x/scale;r=np.random.default_rng(42).standard_normal(len(t))*1.e-9
          print('probe',obj(t)[1]@r,.5*(obj(t+r)[0]-obj(t-r)[0]),flush=True)
          val,direction=shifted2(x[-nnz:],temp)
          uv=np.r_[x[:-nnz],val.ravel()]
          gr=np.empty(len(uv))
          v0=evf(V.ctypes.data,uv.ctypes.data,gr.ctypes.data,mat.ctypes.data,mat.shape[2],q.ctypes.data,q.shape[2],mu0,ct.byref(out))
          gr[piv:piv+23]-=2*np.pi
          g=np.r_[gr[:-nres],chain2(x[-nnz:],gr[-nres:],direction)]
          v=obj(t)[0]
          error=np.abs(gf-g)
          print("match",v+v0-2*np.pi*x[piv:piv+23].sum(),error.max(),error.argmax(),trace,flush=True)
          assert error.max()<1.e-4
       xi,cn,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('ITS',1))),m=int(os.getenv("HIST",8)),bounds=bounds,factr=1e5,pgtol=1.e-10)
       x=xi*scale
       if os.getenv("SHOW"):print("step",it,r0,-cn,trace,round(time.process_time(),2),flush=True)
    return x
def eval_schedule(sched):
    mode=int(os.getenv("MODE",2))
    if mode==1:return [sched[i] for i in [1,3,5]]
    if mode==2:return [(22,.000005,.00055,350),(29,.000002,.00016,470),(34,.00000055,.00005,640),(43,.00000026,.000026,850)]
    if mode==3:return [(29,.000002,.00020,650),(37,.0000006,.00005,750),(43,.00000026,.000019,950),(49,.00000016,.00001,1200)]
    if mode==4:return [(25,.0000018,.00019,350),(35,.0000006,.00005,500)]
    return sched
def trial(c,x,n=49):
    y=expand(x[:-nnz])
    raw,goal,*_=c.scan(x,n)
    base,(_,L,h,W)=shifted2(x[-nnz:])
    hh=2*h.transpose(0,2,1)@W@h
    form=base[:,6:27]-hh[:,a1,a2]
    form[:,:6]+=float(os.getenv('BIAS',5.e-6))
    arr=np.r_[y[:3312]*2**25,y[3312:]*2**28,goal*2**28]
    scaled=np.r_[center*2**20,form.ravel()*2**28,h.ravel()*2**26,W[:,q1,q2].ravel()*2**28,x[-nC:]*2**28]
    assert max(np.abs(arr).max(),np.abs(scaled).max())+1<2**31
    w=np.rint(arr).astype('<i4')
    d=np.rint(scaled).astype('<i4')
    return raw,w,d
def run(input_npz,output_bin):
    with np.load(input_npz) as q:
        X=q['X'];t=q['center'];x=q['x']
    assert X.shape==(63,2) and X.dtype==np.dtype('<i4') and t.shape==(63,)
    assert 319<=X.min()<=X.max()<=828 and np.all(X[:,0]<X[:,1])
    set_center(t)
    c=Speed(X)
    assert x.dtype==np.dtype('<f8') and x.shape in ((3871,),(12754,))
    y=convert(x) if len(x)==3871 else x
    print('sampled initial margin',c.scan(y,41)[0],flush=True)
    for i in range(int(os.getenv('NIT',3))):
        y=refine(c,y,6)
        np.savez(str(output_bin)+'.npz',X=X,center=center,x=y)
        d,w,b=trial(c,y)
        print('pass',i+1,'sampled margin',d,'CPU',round(time.process_time(),2),flush=True)
        if d<=0:continue
        for ev in (replay.vector,replay.scalar):
            ok,z=replay.verify(X,w,b,ev)
            print('interval',ok,z,flush=True)
            if ok!=1:break
        else:
            with open(output_bin,'xb') as f:np.r_[X.ravel(),w,b].astype('<i4').tofile(f)
            return
    print('unresolved')
    raise SystemExit(2)
if __name__=="__main__":run(*sys.argv[1:])
