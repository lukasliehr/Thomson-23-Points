from linear import *
class Rate(Linear):
 def fit(self,w,steps=8,mode=0,show=False):
    st=time.process_time();s=self.s;lim=self.lim
    v=prep(s,w);x=reduce(v);active=None
    pair=self.pair.reshape(190,800,10)
    V=s.ids;gf=np.empty_like(x);out=ct.c_double()
    scale,bounds=self.scale,self.bounds
    sched=[(11,.000077,115),(14,.000025,140),(17,.000011,175),(20,.0000049,209),(24,.0000024,300),(27,.00000115,415),(31,.00000061,590),(36,.00000036,810)]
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
       xi,c,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('CYCLE',1))),m=(9 if it<5 else 13),bounds=bounds,factr=1e5,pgtol=1.e-10)
       x=xi*scale
       if show:print('step',it,info['nit'],round(r0,7),round(-c,7),round(time.process_time()-st,3),flush=True)
       if it not in [3,5,7]:continue
       if it==3 and -.0020 < -c < .013:continue
       if it==5 and -.00040 < -c < .0025:continue
       y=expand(x);raw,goal,*_=self.sample(y,[0,0,0,29,0,35,0,41][it])
       arr=np.r_[y[:3312]*2**25,y[3312:]*2**28,goal*2**28]
       assert abs(arr).max()<2**31
       w=np.rint(arr).astype('<i4')
       yield it,raw,w
