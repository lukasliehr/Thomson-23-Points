from bound import *
from numpy.polynomial.legendre import legval

def low(d,k,x):
    r=d.records[k]
    X0=center[r[1]]
    s,o=r[0],r[2]
    w=d.width
    z1=np.r_[0,d.coef[s]@x];z2=np.r_[0,d.coef[o]@x]
    F0=d.g0[k]@x
    g0=d.gg[k]@x
    B=d.geqs[k]@x
    sides=[]
    for f,ax,j,v in r[-1]:
        i0=np.roll(X0[ax],-j)
        g=np.array([ang(i0+1j*1e-16*u).imag/1e-16 for u in np.eye(3)])
        dat=x[2*f*19:(2*f+2)*19].reshape(2,19)
        cf=(dat[j] if j!=2 else -dat.sum(0))[9:]
        sides.append((ax,j,v,g,ang(i0),cf))
    def fun(Y):
        u=Y*w; X=X0+u;t=X[:,0]; h=opp(X.T)
        out=(2-2*t)**-.5+(2-2*h)**-.5-x[-1]*((t-center[s])**2+(h-center[o])**2)
        out+=legval(t,z1)+legval(h,z2)
        out-=F0+u@g0+.5*np.sum((u@B)*u,axis=1)
        for ax,j,v,g,a0,cf in sides:
            a=ang(np.roll(X[:,ax].T,-j,axis=0))
            out+=a*x[d.asl.start+v]-x[d.theta]*sum(adj[rootv[v]])*(a-a0-np.roll(u[:,ax].T,-j,axis=0).T@g)**2
            r,t,w0=u[:,ax].T
            out+=w0*(w0*(cf[0]*w0+cf[1]*t+cf[4]*r)+t*(cf[2]*t+cf[5]*r)+cf[7]*r*r)+t*t*(cf[3]*t+cf[6]*r)+r*r*(cf[8]*t+cf[9]*r)
        return out/(w*w)
    seeds=np.array(list(itertools.product([-1.,0.,1.],repeat=5)))
    seeds=seeds[np.max(abs(seeds),axis=1)>0]
    D=seeds.copy()
    S=(D==0).astype(float)
    for it in range(3):
        h=.0005
        K=np.eye(5)*h
        q=np.vstack((np.zeros((1,5)),K,-K,[K[i]+K[j] for i,j in choose(range(5),2)]))
        t=fun((D+q[:,None,:]).reshape(-1,5)).reshape(len(q),-1)
        g=(t[1:6]-t[6:11]).T/(2*h)
        H=np.zeros((len(D),5,5))
        ii=np.arange(5)
        H[:,ii,ii]=(t[1:6]+t[6:11]-2*t[0]).T/h**2
        for a,(i,j) in enumerate(choose(range(5),2)):H[:,i,j]=H[:,j,i]=(t[11+a]-t[i+1]-t[j+1]+t[0])/h**2
        H*=S[:,:,None]*S[:,None,:]
        H[:,ii,ii]+=1-S
        H[:,ii,ii]+=np.maximum(0,.01-np.linalg.eigvalsh(H)[:,[0]])
        dir=np.linalg.solve(H,(S*g)[:,:,None])[:,:,0]
        cand=np.clip(D[None,:,:]-np.array([0.,.25,.5,1.])[:,None,None]*dir,-1.,1.)
        val=fun(cand.reshape(-1,5)).reshape(len(cand),-1)
        D=cand[val.argmin(0),np.arange(len(D))]
    V=fun(D)/np.sum(D*D,axis=1)
    ids=[V.argmin()]
    for j in np.argsort(V)[:50]:
        if np.min(np.linalg.norm(D[ids]-D[j],axis=1))>.25:ids.append(j)
        if len(ids)>=6:break
    return D[ids],V[ids]
def optimize(d,do,niter=21):
   use=np.empty((0,))
   for it in range(niter):
      x=d.solve()
      if abs(x[-1])>1.:break
      minima=[]
      for k in range(11):
          S,v=low(d,k,x)
          minima.append(v.min())
          if v.min()<-2.e-5:
              S=S[v<-2.e-5]
              F=d.eval(k,center[d.records[k][1]]+d.width*S)
              d.cuts[k]=np.vstack([d.cuts[k],F])
      print(it,np.round(minima,5),flush=True)
      Z=np.zeros((d.L,23,23))
      for l,V,q in d.meta:
          ii,jj=np.tril_indices(V.shape[1])
          W=np.empty((V.shape[1],)*2)
          W[ii,jj]=W[jj,ii]=x[q]/np.where(ii==jj,1,np.sqrt(2.))
          Z[l-1]+=V@W@V.T
      H=np.array([X@x for X in d.geqs]);Q=aggregate(d.geqs)@x
      Q+=2*x[d.theta]*(d.A.T@d.A)
      np.savez(do+'.npz',vals=x,Z=Z,H=H,lam=x[d.asl],theta=x[d.theta],cost=x[-1],w=d.width)
      if min(minima)>-2.e-5 or x[-1]<-.003:break
if __name__=='__main__':
    L=int(sys.argv[1]); w=float(sys.argv[2]); do=sys.argv[3]
    d=Whole(L,3);d.setup(w,q=24);optimize(d,do)
