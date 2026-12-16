"""Fit angular polynomials including bounded odd hinge functions."""
from ring import *
def selected(As,palette):
    A=As
    d=A.sum(1)
    c=np.clip(d,palette[0],palette[-1])
    offset=np.array([np.sum(2*np.pi*(d[c==k]/k-1)) for k in palette])
    edges=np.flatnonzero(A[I,J]);inc=np.empty((63,2),int)
    pair=list(combinations_with_replacement(palette,2))
    case=list(combinations_with_replacement(palette,3))
    fr=np.zeros(len(case),float)
    for r,p in enumerate(edges):
        i,j=I[p],J[p];a,b=sorted([c[i],c[j]])
        k,l=np.flatnonzero(A[i]*A[j]);s=pair.index((a,b))*len(palette)
        inc[r]=[s+palette.index(c[k]),s+palette.index(c[l])]
        for t in (k,l):fr[case.index(tuple(sorted((a,b,c[t]))))]+=1
    assert np.all(fr%3==0)
    return edges,inc,fr/3,offset
class Wider:
    def __init__(self,degrees,K=9,mode=0):
        self.degrees=degrees
        self.mode=mode
        self.faces=list(combinations_with_replacement(degrees,3))
        self.pairs=list(combinations_with_replacement(degrees,2))
        self.K=K
        self.n=len(degrees)
        self.h=6*(1+int(mode>0))
        self.nh=self.h*len(self.pairs)
        self.nb=K*self.n*len(self.pairs)
        self.length=self.n+self.nh+self.nb
        self.frames=[]
        for ff in self.faces:
            ai=[degrees.index(d) for d in ff]
            pi=[self.pairs.index(tuple(sorted((ff[(i+1)%3],ff[(i+2)%3])))) for i in range(3)]
            qi=[p*self.n+j for p,j in zip(pi,ai)]
            self.frames.append((ai,pi,qi))
    def coords(self,x):
        return x[:self.n],x[self.n:self.n+self.nh].reshape(-1,self.h),x[self.n+self.nh:].reshape(-1,self.K)
    def init(self):
        x=np.zeros(self.length)
        l,h,b=self.coords(x)
        low=json.loads((src/'angles/low.json').read_text())
        high=json.loads((src/'angles/high.json').read_text())
        for i,d in enumerate(self.degrees):l[i]=low['lam'][min(d-4,2)]
        for i,(a,c) in enumerate(self.pairs):
            k=list(combinations_with_replacement((4,5,6),2)).index((min(a,6),min(c,6)))
            h[i,:6]=low['H'][k]
            for j,d in enumerate(self.degrees):
                b[i*self.n+j,:6]=low['B'][3*k+min(d-4,2)]
        return x/1e12
    def basis(self,t):
        return Ch((t-.56)/.26,self.K)[...,1:]
    def features(self,pt):
        u,v,w=[np.roll(pt,k,axis=1) for k in range(3)]
        DD=np.sqrt(1-(u*u).sum(1)+2*u.prod(1))
        ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
        J=((1+2*pt-pt.sum(1)[:,None])/DD[:,None])[:,:,None]
        Q=cutfit.Hbasis(pt)
        H=Q*J
        if self.mode>0:
            odd=J/(1+self.mode*np.abs(J))
            H=np.concatenate([H,Q*odd],axis=2)
        return ang,H,self.basis(pt)
    def matrix(self,feat,ii,indices):
        ff=self.faces[ii]
        ai,pi,qi=self.frames[ii]
        ang,H,B=feat
        A=np.zeros((len(indices),self.length))
        for i,d in enumerate(ff):
            A[:,ai[i]]+=ang[indices,i]-2*np.pi/d
            h=self.n+self.h*pi[i]
            A[:,h:h+self.h]-=H[indices,i,:]
            b=self.n+self.nh+self.K*qi[i]
            A[:,b:b+self.K]-=B[indices,i,:]
        return A
    def losses(self,x,feat):
        ang,H,B=feat
        l,h,b=self.coords(x)
        aa=np.array([np.stack([(ang[:,i]-2*np.pi/d)*l[j] for j,d in enumerate(self.degrees)]) for i in range(3)])
        hh=[H[:,i,:]@h.T for i in range(3)]
        bb=[B[:,i,:]@b.T for i in range(3)]
        vals=[]
        for ai,pi,qi in self.frames:
            vals.append(sum(aa[i,ai[i]]-hh[i][:,pi[i]]-bb[i][:,qi[i]] for i in range(3)))
        return np.array(vals)
    def graphdata(self,A):return selected(A,self.degrees)
    def coefs(self,A,x,floor=None):
        e,inc,fr,offset=self.graphdata(A)
        C=np.zeros((253,self.K+1))
        l,_,B=self.coords(x)
        C[e,1:]=B[inc].sum(1)
        if floor is not None:C[e,0]+=(fr@floor+offset@l)/len(e)
        return C
def wider_fit(bank,Gs,name,steps):
    t0=time.time();x0=bank.init();m=bank.length
    print('start',name,len(Gs),x0.shape,bank.degrees,bank.K,bank.mode,flush=True)
    wt=np.zeros(len(bank.faces));data=[];F=[];offs=np.zeros(bank.n)
    scales=np.ones((34,23))
    scales[np.cumsum([0]+list(RANKS)[:-1])]=(.025/np.array([.55,.44,.329,.230,.139,.070]))[:,None]
    for A in Gs:
        bounds,edges,op,mul=gr(A)
        e,inc,fr,offset=bank.graphdata(A)
        pts=np.linspace(*bounds.T,40).T
        sp=np.ascontiguousarray(2*Le(pts,6));b=-(2-2*pts)**(-.5);sp[:,:,0]=b
        C=np.ascontiguousarray(bank.coefs(A,x0)[:,:7])
        s,f=proposal(bounds,C)
        F.append(f/scales);wt+=fr;offs+=offset
        data.append((e,inc,sp,b[e]))
    wt/=len(Gs);offs/=len(Gs)
    print('face histogram',wt.tolist(),flush=True)
    from scipy.optimize import fmin_l_bfgs_b
    edgev=bank.basis(np.linspace(.3122,.808,40))
    scale=np.ones(m)*float(os.environ.get("BSCALE",".008"))
    scale[:bank.n]=float(os.environ.get("LSCALE",".035"))
    scale[bank.n:bank.n+bank.nh]=float(os.environ.get("HSCALE",".011"))
    bounds=[(-5,5) if j<bank.n else (0,1.3) if j<bank.n+bank.nh else (-.4,.4) for j in range(m)]
    bounds=[(a/scale[i],b/scale[i]) for i,(a,b) in enumerate(bounds)]+[(None,None)]*np.size(F)
    P=np.r_[x0/scale,np.ravel(F)]
    mass=np.zeros((253,40));gradF=np.empty_like(F)
    feat=bank.features(grid(4));idx=np.arange(len(feat[0]))
    active=[bank.matrix(feat,i,idx) if w else np.zeros((0,m)) for i,w in enumerate(wt)]
    rng=np.random.default_rng(42)
    outer=np.array([9,11,13,14,16,17,18,19,21,21,22,22,23,23])
    for it in range(steps):
        mu=[.0015,.00055,.00025,.00015,.00009,.00006,.00004,.000025,.000018,.000012][min(it,9)]
        pt=grid(outer[it]);feat=bank.features(pt)
        x=P[:m]*scale
        scores=bank.losses(x,feat)
        CS=[]
        for i,(ff,w) in enumerate(zip(bank.faces,wt)):
            if not w:continue
            u=np.argsort(scores[i])[:180]
            active[i]=np.vstack([active[i],bank.matrix(feat,i,u[:55])])
            pts=np.r_[u,rng.integers(len(pt),size=210)]
            M=np.vstack([active[i],bank.matrix(feat,i,pts)])
            sel=np.flatnonzero(np.any(M!=0,axis=0))
            CS.append((i,sel,np.ascontiguousarray(M[:,sel])))
        def fun(P):
            x=P[:m]*scale
            f=np.ascontiguousarray(P[m:].reshape(gradF.shape)*scales)
            B=bank.coords(x)[2]
            val=0.;g=np.zeros(m)
            gB=bank.coords(g)[2]
            for j,(e,inc,sp,b) in enumerate(data):
                sp[e,:,0]=b-B[inc].sum(1)@edgev.T
                val+=libs().joint(f[j].ctypes.data,gradF[j].ctypes.data,sp.ctypes.data,mass.ctypes.data,mu)
                v=mass[e]@edgev
                np.add.at(gB,inc[:,0],-v)
                np.add.at(gB,inc[:,1],-v)
            val/=len(data);g/=len(data)
            for i,sel,M in CS:
                z=-(M@x[sel]);mx=z.max()
                w=np.exp((z-mx)/(mu*.18))
                val+=wt[i]*(mx+mu*.18*np.log(w.sum()))
                g[sel]-=wt[i]*(w@M)/w.sum()
            val-=offs@x[:bank.n];g[:bank.n]-=offs
            reg=.00002
            val+=reg*x@x;g+=2*reg*x
            return val,np.r_[g*scale,(gradF*scales).ravel()/len(data)]
        P,c,det=fmin_l_bfgs_b(fun,P,maxiter=370 if it<3 else 520,bounds=bounds,m=18,factr=1e6)
        x=P[:m]*scale
        floor=bank.losses(x,feat).min(1)
        loss=sum(wt[i]*(floor[i]-np.min(M@x[sel])) for i,sel,M in CS)
        print(it,'sec',round(time.time()-t0,1),'score',round(-c,6),'viol',round(loss,7),'lam',bank.coords(x)[0].round(5),flush=True)
        np.savez(name+'.npz',x=x,degrees=bank.degrees,K=bank.K,mode=bank.mode,floor=floor,wt=wt)
if __name__=='__main__':
    name,colors,K,mode,n,steps=sys.argv[1:7]
    keys=np.random.default_rng(int(os.environ.get("SEED","619"))).choice(len(queue),size=int(n),replace=False)
    A=[adj(queue[i]) for i in keys]
    deg=tuple(map(int,colors))
    wider_fit(Wider(deg,int(K),int(mode)),A,name,int(steps))
