from crownspeed import *
import numpy as np
from pathlib import Path
from scipy.optimize import fmin_l_bfgs_b
import mtree
from joint import transition
import pivotfit
from pivotfit import modify,home,constrained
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
       from physical import cap
       Q=cap(Q)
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
def root(tag,t):
   p=Path('mtree')/tag;X=np.fromfile(p/'root','<i4').reshape((63,2))
   for j,v in enumerate(t):
       e,m=json.loads((p/f'n{t[:j]}.json').read_text())[0]
       X[e,int(v)]=m
   y=json.loads((p/f'n{t}.json').read_text())
   x=np.load(p/f'n{t[:-1]}.npy')
   return X,x,y
def test(t):
   X,x,y=root('j150',t)
   q=Quick(X)
   out=[]
   for n in (3,5):
       tick=time.process_time();w=frozen(q,x,n)
       raw,vec,cov,ret=classify(q,w,False,29)
       out.append((n,round(raw,6),int(ret[0]),round(time.process_time()-tick,2)))
   print('bench',t,'parent',int(y[0]is None),round(y[1],6),round(y[3],2),*out,flush=True)
if __name__=='__main__':
    os.environ.update(H='55',B='22',G='85',ITS='.59')
    paths=sorted(Path('mtree/j150').glob('n*.json'))[1:];paths=[a.stem[1:]for a in paths if len(a.stem)>5]
    paths=np.random.default_rng(42).choice(paths,18,replace=False)
    with mp.Pool(2)as pool:pool.map(test,paths,chunksize=1)
