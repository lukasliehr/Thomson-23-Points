"""Find scalar envelope by a cutting-plane LP. Floating calculations only propose coefficients."""
from cut import *
from scipy.optimize import minimize_scalar
b=.808
lo=np.arcsin(np.sqrt((1-b)/(2*(1-.81**2))))
def products(y):
 l,x,z=y.T
 a=l+(np.pi-3*l)*x
 c=l+(np.pi-3*l)*(1-x)*z
 u=np.stack([a,c,np.pi-a-c],-1)
 return 1-((1-b)/np.sin(l)**2)[:,None]*np.sin(u)**2
def locations(t):
 p=1-t;D=1-(t*t).sum(1)+2*t.prod(1)
 d2=D/(D+2*p.prod(1));s=np.sqrt(1-d2)
 l=np.arcsin(np.sqrt((1-b)/2)/s)
 a=np.arcsin(np.sqrt(p/2).clip(0,1)/s[:,None]) if False else np.arcsin(np.minimum(1,np.sqrt(p/2)/s[:,None]))
 a=np.where(1+2*t-t.sum(1)[:,None]<0,np.pi-a,a)
 r=np.maximum(1.e-10,np.pi-3*l)
 x=(a[:,0]-l)/r
 y=(a[:,1]-l)/np.maximum(1.e-10,r*(1-x))
 return np.c_[l,x,y]
def compute(s,n,suffix,labels,req,mode=0):
 C,rep=census()
 off=2*np.pi*s.lam[labels]-np.arange(4,9)[:,None]*s.off[labels]
 A1=s.obj+11.5*s.leg.sum(0)-190*s.floor+C@off
 s.bd[s.L+2+2*s.p:s.L+4+2*s.p]=[(0,0)]*2
 t=space(n);M,f=s.mat(t)
 z=np.linspace(-1,.5264,10241);fp=(2-2*z)**-.5;A0=legs(z,s.L)[:,1:]@s.leg+s.floor
 idx=np.arange(0,len(z),128);sel=[np.arange(0,len(t),max(1,len(t)//50)) for g in s.cls]
 add=[];add_rhs=[]
 prev=None
 for step in range(64):
  A=np.vstack([A0[idx],A1[req]]+[M[p]@s.opt[j] for j,p in enumerate(sel)]+add)
  rhs=np.concatenate([fp[idx],np.zeros(req.sum())]+[f[p] for p in sel]+add_rhs)
  r=linprog(-s.obj,A_ub=csc_matrix(A),b_ub=rhs,bounds=s.bd,options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9,'threads':1})
  assert r.success,r.message
  X=r.x
  sl=fp-A0@X;idx=np.union1d(idx,np.argsort(sl)[:10])
  Y=s.opt@X;V=f[:,None]-M@Y.T
  worst=V.min(0);vl=min(sl.min(),worst.min())
  if step>=6 and (vl>=-0.00005 or step>14):
   leg=s.leg@X
   for q in np.flatnonzero((sl[1:-1]<sl[:-2])&(sl[1:-1]<=sl[2:])&(sl[1:-1]<.0001))+1:
    def obj(y):return 1/np.sqrt(2-2*y)-np.polynomial.legendre.legval(y,np.r_[s.floor@X,leg])
    res=minimize_scalar(obj,bounds=[z[q-1],z[q+1]],method='bounded',options={'xatol':1.e-12})
    add.append(legs(res.x,s.L)[:,1:]@s.leg+s.floor);add_rhs.append(np.atleast_1d((2-2*res.x)**-.5));vl=min(vl,res.fun)
   for j in np.flatnonzero(worst<.0005):
    idx0=V[:,j].argsort()[:360]
    seeds=[]
    for q in idx0:
     if len(seeds)>=8:break
     if all(np.linalg.norm(t[q]-t[i])>.032 for i in seeds):seeds.append(q)
    def sub(y):
     U0,v0=s.mat(products(y[None,:]))
     return (v0-U0@Y[j])[0]
    for v0 in locations(t[seeds]):
     mm=minimize(sub,v0,method="L-BFGS-B",bounds=[(lo,np.pi/3),(0,1),(0,1)],options={'ftol':1.e-13,'gtol':1.e-9,'maxiter':55})
     V0,g0=s.mat(products(mm.x[None,:]))
     add.append(V0@s.opt[j]);add_rhs.append(g0)
     vl=min(vl,mm.fun)
  if step%3==0:print(step,len(A),X[0]-U,vl,flush=True)
  if vl>=-3.e-9 and step>=6:break
  for j in np.flatnonzero(worst<-1e-8):
    ix=np.argpartition(V[:,j],8)[:8]
    sel[j]=np.union1d(sel[j],ix)
 gain=(X[0]-U)-A1@X
 Xh=(s.H@X)
 print('gap',X[0]-U,'coverage',rep[gain>.0002].sum(),'weak',s.weak@X,'lam',s.lam@X,'off',s.off@X,'active',np.sum(s.H@X>1.e-8),flush=True)
 print('terms',Xh.round(7),s.leg@X,s.floor@X,flush=True)
 def integers(x):return np.rint(x*1.e12).astype('i8').tolist()
 rows=[]
 for a in range(s.hp):
  r=[]
  for j,c in enumerate(integers(Xh[a])):
   if c>0:r.append([round(10000*s.knots[j//len(s.r)]),round(s.r[j%len(s.r)]),c])
  rows.append(r)
 raw=dict(labels=labels,leg=integers(s.leg@X),floor=integers(s.floor@X)-10000,lam=integers(s.lam@X),offset=integers(s.off@X),hinges=rows,allowance=350000)
 Path(suffix+'.json').write_text(json.dumps(raw,separators=(',',':'))+'\n')
 np.savez(suffix+'.npz',X=X,C=C,rep=rep,gain=gain,Y=s.opt@X,H=Xh)
if __name__=='__main__':
 C,rep=census()
 n,L,p,mode,h,b0,e=map(int,sys.argv[1:8])
 labels={1:[0]*5,2:[0,0,1,1,1],3:[0,0,1,1,2],4:[0,1,2,2,3],5:list(range(5))}[p]
 req=(C@[1,0,0,1,2]>=b0)&(C[:,4]>=e)
 compute(Rule(L,p,mode,h),n,sys.argv[8],labels,req)
