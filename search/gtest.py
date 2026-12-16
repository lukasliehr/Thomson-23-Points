from forest import *
def flatten(F):
 n=np.linalg.svd(F,full_matrices=False)
 Z=(n[1][:,:,None]*n[2]);Z=np.pad(Z,((0,0),(0,1),(0,0)))
 return Z,n[1]
def prep(s,w):
 x=s.setup(w)
 F,sv=flatten(x[:3312].reshape(6,24,23))
 x[:3312]=F.ravel()
 return x
meta=json.loads((base/'candidate/graph.json').read_text())
with lzma.open(base/'stage3/remaining/charts.jsonl.xz') as f:
 entry=next(q for q in map(json.loads,f) if q['queue_index']==1755)
perm=entry['chart_to_queue']
A=adj(src0[1755])
assert np.array_equal(A[np.ix_(perm,perm)],np.asarray(meta['adjacency']))
F,E,D,T=mat(A)
orbit=np.zeros(63,int);center=np.zeros(63);r0={}
for k,m in enumerate(meta['pair_orbits']):
 if k<37:continue
 for a,b in m['entries']:
    i,j=sorted((perm[a],perm[b]));e=np.flatnonzero((I[E]==i)&(J[E]==j))[0]
    orbit[e]=k;center[e]=float(m['t'])
    if [a,b]==m['pair']:r0[k]=int(e)
def gen(l,u=None):
 if u is None:u=l
 low=np.floor((center-l)*1024).astype(int);hi=np.ceil((center+u)*1024).astype(int)
 return np.c_[np.maximum(542,low),np.minimum(828,hi)]
def cuts(X):
 return [(e,k,int(X[e,k])) for e in range(63) for k in (0,1) if X[e,k]!=(319,828)[k]]
@lru_cache(28)
def sub(n):
 t=np.linspace(0,1,n)
 return np.stack(np.meshgrid(t,t,t,indexing='ij'),axis=-1).reshape(-1,3)
rk=[0,19,29,36,43,49,55]
piv=23*55
ix=np.concatenate([np.arange(24*j,24*j+r) for j,r in enumerate(np.diff(rk))])
def reduce(x):return np.r_[x[:3312].reshape(144,23)[ix].ravel(),x[3312:]]
def expand(x):
 out=np.zeros(144*23+len(x)-piv)
 out[:3312].reshape(144,23)[ix]=x[:piv].reshape(55,23)
 out[3312:]=x[piv:]
 return out
libjet=ct.CDLL('./j.so');evj=libjet.evaluate
evj.argtypes=[ptr,ptr,ptr,ptr,ct.c_int,ptr,ct.c_int,ct.c_double,ptr];evj.restype=ct.c_double
def shape(s):
 fac=np.full((55,23),1.)
 fac[rk[:-1]]=np.array([.055,.066,.094,.136,.21,.39])[:,None]
 l,h,b,m,r=map(float,os.getenv('SC','0.37,0.44,0.044,0.51,0.079').split(','))
 scale=np.r_[fac.ravel(),np.repeat(l,23),np.tile(np.r_[np.repeat(h,6),np.repeat(h*1.6,6)],63),np.tile(np.r_[np.repeat(b,6),np.repeat(.42*b,4)],63),np.tile([m,m,r],63)]
 bounds=[(None,None)]*piv+[(-3/l,3/l)]*23+[(0,1.1/h)]*756+[(-.5/b,.5/b)]*630
 for ok in s.active:bounds+=[(0,1.8/m),(0,1.8/m),(-1/r,1/r)] if ok else [(0,0)]*3
 return scale,bounds
class Cube:
 def __init__(self,X):
    self.X=X
    self.s=s=Box(src0[1755],cuts(X))
    self.lim=X/1024.
    self.pair=s.pairs(400)
    self.scale,self.bounds=shape(s)
 def sample(self,x,n):
    s=self.s;lim=self.lim;pair=self.pair
    M,Z=s.coeff(x);m=M[:,1:].reshape(42,3,32)
    t=np.linspace(*lim.T,n).T
    h=H(t);B=C(t)
    c=np.einsum('fmj,fmij->fmi',m[:,:,1:7],-Le(t,6)[s.D,: ,1:])+ .5*(2-2*t[s.D])**-.5
    c+=np.einsum('fmj,fmij->fmi',m[:,:,19:29],B[s.D])
    q=-np.einsum('fmj,fmij->fmi',m[:,:,7:13],h[s.D])
    z=-np.einsum('fmj,fmij->fmi',m[:,:,13:19],h[s.D])
    def byaxis(t,k):
      sh=[42,1,1,1];sh[k+1]=n;return t.reshape(sh)
    tt=[byaxis(t[s.D[:,j]],j) for j in range(3)]
    u,v,w=tt
    d=np.sqrt(1-u*u-v*v-w*w+2*u*v*w)
    val=np.zeros_like(d)
    for j in range(3):
       u,v,w=tt[j:]+tt[:j];r=(1+u-v-w)/d
       y=np.clip((.69-u)/.24,0.,1.);y=y*y*(3-2*y)
       p=(v+w)/np.sqrt(2+2*u)
       a0=m[:,j,29,None,None,None];b0=m[:,j,30,None,None,None];c0=m[:,j,31,None,None,None]
       val+=byaxis(c[:,j],j)+m[:,j,0,None,None,None]*np.arctan2(d,u-v*w)
       val+=r*(byaxis(q[:,j],j)+byaxis(z[:,j],j)/(1+10*np.abs(r)))
       val+=y*(a0*(p-.75)-.5*c0)+(1-y)*b0*(d/np.sqrt(1-u*u)-.6)
    vv=val.reshape(42,-1)
    h=np.zeros((190,3));h[s.opp>=0]=x[4721:].reshape(63,3)[s.opp[s.opp>=0]]
    coeff=np.c_[np.ones(190),Z[s.R],h]
    cost=np.einsum('ijkl,il->ijk',pair,coeff)
    raw=vv.min(1).sum()+cost.min((1,2)).sum()-U-x[:3312]@x[:3312]-2*np.pi*x[3312:3335].sum()
    goal=vv.min(1)-23*np.pi/63*x[3312:3335][s.F].sum(1)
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
    y=expand(x);raw,goal,*_=self.sample(y,29)
    arr=np.r_[y[:3312]*2**25,y[3312:]*2**28,goal*2**28]
    assert abs(arr).max()<2**31
    w=np.rint(arr).astype('<i4')
    return raw,w
 def points(self,w):
    n=21
    s=self.s
    raw,goal,M,vv,cost=self.sample(s.setup(w),n)
    u=np.zeros((63,n))
    for k in range(3):np.add.at(u,s.D[:,k],vv.reshape(42,n,n,n).min(tuple(z+1 for z in range(3) if z!=k)))
    u-=u.min(1,keepdims=True)
    cuts0=[]
    for e,r in enumerate(u):
      t=np.linspace(*self.X[e],n)
      for j in range(2,n-2):
        if min(t[j]-t[0],t[-1]-t[j])<28:continue
        score=r[j]-4*max(min(r[:j]),min(r[j+1:]))
        cuts0.append((score,e,int(round(t[j]))))
    chosen={}
    for score,e,m in sorted(cuts0,reverse=True):
      if e not in chosen:chosen[e]=(m,score)
    return chosen
def floor():
 return gen(.033,.25)
def top(k):
 d=entry['exterior'][next(j for j,p in enumerate(entry['exterior']) if p['orbit']==k and p['direction']=='<=')]
 return -((-d['boundary_e9']*1024)//10**9)
