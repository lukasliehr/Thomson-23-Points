"""Numerical joint fit of a reusable face correction and harmonic circulants."""
from inputs import *
from scipy.optimize import fmin_l_bfgs_b
from scipy.sparse import csr_matrix
from scipy.special import softmax
import cutfit
from functools import lru_cache
import warnings
warnings.filterwarnings('ignore',category=DeprecationWarning)
def link(A,i):
    v=np.flatnonzero(A[i]);d=len(v)
    out=[v[0]]
    for j in range(1,d):
        opts=[x for x in v if x not in out and A[x,out[-1]]]
        out.append(opts[0])
    assert A[out[-1],out[0]] and len(set(out))==d
    return out
def feature_face(pt,ell):
    # For p=(t,u,v) in one face, t opposite the root and u,v its spokes.
    # Return diagonal, cosine, sine for every (l,m) with 1<=l<=ell, 0<=m<=l.
    t,u,v=pt.T
    z=t-u*v+1j*np.sqrt(1-t*t-u*u-v*v+2*t*u*v)
    result=[]
    for l in range(1,ell+1):
        for m in range(l+1):
            f=np.polynomial.legendre.Legendre.basis(l).deriv(m)
            h=f(u);j=f(v)
            sc=(2. if m else 1.)*math.factorial(l-m)/math.factorial(l+m)
            f1=sc*h*j*z**m
            diag=sc*.5*((1-u*u)**m*h*h+(1-v*v)**m*j*j)
            result.extend([diag,f1.real,f1.imag])
        assert np.max(abs(sum(result[-3*(l+1)+1::3])-Le(t,l)[:,l]))<1e-8
        assert np.max(abs(sum(result[-3*(l+1)::3])-1))<1e-8
    return np.array(result).T
class Bank:
    def __init__(self,degrees,targets,ell):
        self.degrees=degrees
        self.targets=targets
        self.ell=ell
        self.faces=list(combinations_with_replacement(degrees,3))
        self.pairs=list(combinations_with_replacement(degrees,2))
        self.cols=[(d,k) for d in targets for k in range(2,d//2+1)]
        self.modes=[(l,m) for l in range(1,ell+1) for m in range(l+1)]
        self.L=np.array([l-1 for l,m in self.modes],int)
        self.n=len(degrees)
        self.nh=6*len(self.pairs)
        self.nb=6*self.n*len(self.pairs)
        # alpha/H/B, gamma, (A/B/C) ring by mode
        self.og=self.n+self.nh+self.nb
        self.oq=self.og+ell*len(self.cols)
        self.length=self.oq+3*len(self.modes)*len(targets)
        self.bl={}
        for i,d in enumerate(targets):
            indices=[self.cols.index((d,k)) for k in range(2,d//2+1)]
            y=np.arange(d)*2*np.pi/d
            Y=np.stack([np.cos(y),np.sin(y)]+[np.cos(k*y) for k in range(2,d//2+1)],axis=0)
            r=self.oq+3*len(self.modes)*i
            self.bl[d]=(indices,Y,slice(r,r+3*len(self.modes)))
    def coords(self,x):
        return x[:self.n],x[self.n:self.n+self.nh].reshape(-1,6),x[self.n+self.nh:self.og].reshape(-1,6),x[self.og:self.oq].reshape(len(self.cols),self.ell)
    def init(self):
        x=np.zeros(self.length)
        l,h,b,g=self.coords(x)
        low=json.loads((src/'angles/low.json').read_text())
        peak=json.loads((src/'angles/peak.json').read_text())
        for i,d in enumerate(self.degrees):l[i]=low['lam'][min(d-4,2)]
        for i,(a,c) in enumerate(self.pairs):
            k=list(combinations_with_replacement((4,5,6),2)).index((min(a,6),min(c,6)))
            h[i]=low['H'][k]
            for j,d in enumerate(self.degrees):
                b[i*self.n+j]=low['B'][3*k+min(d-4,2)]
        return x/1e12
    def constraints(self,x,mu):
        # A is the smallest admissible diagonal coefficient, with optional smoothing.
        grad=[]
        if not len(self.targets):return grad
        gamma=self.coords(x)[3]
        for d,(ix,Y,r) in self.bl.items():
            bc=x[r].reshape(-1,3)
            mat=-bc[:,1:]@Y[:2]-gamma[ix].T[self.L]@Y[2:]
            hi=mat.max(1)
            if mu:
                v=np.exp((mat-hi[:,None])/mu)
                z=v.sum(1)
                bc[:,0]=hi+mu*np.log(z)
                grad.append((ix,r,-(v/z[:,None])@Y.T))
            else:bc[:,0]=hi
        return grad
    def back(self,g,duals):
        GG=self.coords(g)[3]
        for ix,r,W in duals:
            gg=g[r].reshape(-1,3)
            z=gg[:,:1]*W
            gg[:,0]=0
            gg[:,1:]+=z[:,:2]
            for i,j in enumerate(ix):GG[j]+=np.bincount(self.L,weights=z[:,i+2])
    def frame(self,pt,ff):
        a,b,c=ff
        pi=[self.pairs.index(tuple(sorted((ff[(i+1)%3],ff[(i+2)%3])))) for i in range(3)]
        ai=[self.degrees.index(d) for d in ff]
        qi=[p*self.n+j for p,j in zip(pi,ai)]
        return ai,pi,qi
    def features(self,pt):
        u,v,w=[np.roll(pt,k,axis=1) for k in range(3)]
        DD=np.sqrt(1-(u*u).sum(1)+2*u.prod(1))
        ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
        H=cutfit.Hbasis(pt)*((1+2*pt-pt.sum(1)[:,None])/DD[:,None])[:,:,None]
        B=base(pt)[:,:,1:]
        ring=[feature_face(np.roll(pt,-k,axis=1),self.ell) for k in range(3)] if self.bl else None
        return ang,H,B,ring
    def matrix(self,feat,ff,indices):
        ai,pi,qi=self.frame(None,ff)
        ang,H,B,R=feat
        A=np.zeros((len(indices),self.length))
        for i,d in enumerate(ff):
            A[:,ai[i]]+=ang[indices,i]-2*np.pi/d
            h=self.n+6*pi[i]
            A[:,h:h+6]-=H[indices,i,:]
            b=self.n+self.nh+6*qi[i]
            A[:,b:b+6]-=B[indices,i,:]
            if d in self.bl:A[:,self.bl[d][2]]-=R[i][indices]
        return A
    def losses(self,x,feat):
        ang,H,B,R=feat
        l,h,b,g=self.coords(x)
        aa=np.array([np.stack([(ang[:,i]-2*np.pi/d)*l[j]-(R[i]@x[self.bl[d][2]] if d in self.bl else 0) for j,d in enumerate(self.degrees)]) for i in range(3)])
        hh=[H[:,i,:]@h.T for i in range(3)]
        bb=[B[:,i,:]@b.T for i in range(3)]
        vals=[]
        for ff in self.faces:
            ai,pi,qi=self.frame(None,ff)
            vals.append(sum(aa[i,ai[i]]-hh[i][:,pi[i]]-bb[i][:,qi[i]] for i in range(3)))
        return np.array(vals)
    def graphdata(self,A):
        e,inc,fr=cutfit.edge_data(A,self.degrees)
        ci=np.zeros((253,len(self.cols)))
        rev=np.zeros_like(A)
        rev[I,J]=np.arange(253);rev+=rev.T
        for i,d in enumerate(A.sum(1)):
            if d not in self.bl:continue
            u=link(A,i)
            for k in range(2,d//2+1):
                j=self.cols.index((d,k))
                for p,l in enumerate(u):
                    v=u[(p+k)%d]
                    assert not A[l,v]
                    ci[rev[l,v],j]+=1
        return e,inc[e],fr,ci
    def coefs(self,A,x,floor=None):
        e,inc,fr,ci=self.graphdata(A)
        C=np.zeros((253,7))
        _,_,B,G=self.coords(x)
        C[e,1:]=B[inc].sum(1)
        if self.ell:
            for k in range(self.ell):
                Gk=np.polynomial.legendre.Legendre.basis(k+1).convert(kind=np.polynomial.Chebyshev)
                C[:,:k+2]-=np.outer(ci@G[:,k],Gk.coef)
        if floor is not None:C[e,0]+=fr@floor/len(e)
        return C
def family(name):
    if name=='full':return [(i,adj(q)) for i,q in enumerate(queue) if defect(adj(q))==0]
    deg={'lo':(4,5,6),'hi':(5,6,7),'mix':(4,5,6,7)}[name]
    return [(i,adj(q)) for i,q in enumerate(queue) if set(adj(q).sum(1))<=set(deg)]
def grid(n):
    T=faceLP.grid(n)
    return np.vstack([T[:,k] for k in permutations(range(3))])
def fit(bank,Gs,name,steps):
    t0=time.time();x0=bank.init();m=bank.length
    print('start',name,len(Gs),x0.shape,bank.degrees,bank.targets,flush=True)
    wt=np.zeros(len(bank.faces));data=[];F=[]
    scales=np.ones((34,23))
    scales[np.cumsum([0]+list(RANKS)[:-1])]=(.025/np.array([.55,.44,.329,.230,.139,.070]))[:,None]
    for A in Gs:
        bounds,edges,op,mul=gr(A)
        e,inc,fr,ci=bank.graphdata(A)
        pts=np.linspace(*bounds.T,40).T
        sp=np.ascontiguousarray(2*Le(pts,6));b=-(2-2*pts)**(-.5)
        C=bank.coefs(A,x0)
        s,f=proposal(bounds,C)
        F.append(f/scales);wt+=fr
        data.append((e,inc,sp,b,ci))
    wt/=len(Gs)
    print('face histogram',wt.tolist(),flush=True)
    from scipy.optimize import fmin_l_bfgs_b
    edgev=base(np.linspace(.3122,.808,40))[:,1:]
    scale=np.ones(m)*.007
    scale[:bank.n]=.045
    scale[bank.n:bank.n+bank.nh]=.012
    scale[bank.og:]=float(os.environ.get("GSCALE",".003"))
    bounds=[(-4,4) if j<bank.n else (0,1.3) if j<bank.n+bank.nh else (-.4,.4) for j in range(m)]
    bounds=[(a/scale[i],b/scale[i]) for i,(a,b) in enumerate(bounds)]+[(None,None)]*np.size(F)
    P=np.r_[x0/scale,np.ravel(F)]
    mass=np.zeros((253,40));gradF=np.empty_like(F)
    feat=bank.features(grid(4));idx=np.arange(len(feat[0]))
    active=[bank.matrix(feat,ff,idx) if w else np.zeros((0,m)) for ff,w in zip(bank.faces,wt)]
    rng=np.random.default_rng(42)
    outer=np.array([8,10,12,13,15,16,17,18,19,20,20,21,21,21])
    for it in range(steps):
        mu=[.0015,.00055,.00025,.00015,.00009,.00006,.00004,.000025,.000018][min(it,8)]
        pt=grid(outer[it]);feat=bank.features(pt)
        x=P[:m]*scale
        bank.constraints(x,0.)
        scores=bank.losses(x,feat)
        CS=[]
        for i,(ff,w) in enumerate(zip(bank.faces,wt)):
            if not w:continue
            u=np.argsort(scores[i])[:180]
            active[i]=np.vstack([active[i],bank.matrix(feat,ff,u[:50])])
            pts=np.r_[u,rng.integers(len(pt),size=210)]
            M=np.vstack([active[i],bank.matrix(feat,ff,pts)])
            sel=np.flatnonzero(np.any(M!=0,axis=0))
            CS.append((i,sel,np.ascontiguousarray(M[:,sel])))
        def fun(P):
            x=P[:m]*scale
            dual=bank.constraints(x,mu*.08)
            f=np.ascontiguousarray(P[m:].reshape(gradF.shape)*scales)
            B=bank.coords(x)[2]
            G=bank.coords(x)[3]
            val=0.;g=np.zeros(m)
            gB=bank.coords(g)[2]
            gG=bank.coords(g)[3]
            for j,(e,inc,sp,b,ci) in enumerate(data):
                sp[:,:,0]=b
                sp[e,:,0]-=B[inc].sum(1)@edgev.T
                if bank.ell:sp[:,:,0]+=.5*np.einsum('pi,pji->pj',ci@G,sp[:,:,1:bank.ell+1])
                val+=libs().joint(f[j].ctypes.data,gradF[j].ctypes.data,sp.ctypes.data,mass.ctypes.data,mu)
                v=mass[e]@edgev
                np.add.at(gB,inc[:,0],-v)
                np.add.at(gB,inc[:,1],-v)
                if bank.ell:gG+=.5*ci.T@np.einsum('pj,pji->pi',mass,sp[:,:,1:bank.ell+1])
            val/=len(data);g/=len(data)
            for i,sel,M in CS:
                z=-(M@x[sel]);mx=z.max()
                w=np.exp((z-mx)/(mu*.18))
                val+=wt[i]*(mx+mu*.18*np.log(w.sum()))
                g[sel]-=wt[i]*(w@M)/w.sum()
            reg=.00002
            val+=reg*x@x;g+=2*reg*x
            bank.back(g,dual)
            return val,np.r_[g*scale,(gradF*scales).ravel()/len(data)]
        P,c,det=fmin_l_bfgs_b(fun,P,maxiter=300 if it<3 else 470,bounds=bounds,m=18,factr=1e6)
        x=P[:m]*scale
        bank.constraints(x,0.)
        floor=bank.losses(x,feat).min(1)
        loss=sum(wt[i]*(floor[i]-np.min(M@x[sel])) for i,sel,M in CS)
        print(it,'sec',round(time.time()-t0,1),'score',round(-c,6),'viol',round(loss,7),'lam',bank.coords(x)[0].round(5),'gamma',np.linalg.norm(bank.coords(x)[3]),flush=True)
        np.savez(name+'.npz',x=x,degrees=bank.degrees,targets=bank.targets,ell=bank.ell,floor=floor,wt=wt)
if __name__=='__main__':
    name,which,ell,n,steps=sys.argv[1:6]
    fam=family(which);idx=np.random.default_rng(17).choice(len(fam),size=int(n),replace=False)
    A=[fam[i][1] for i in idx]
    deg={'lo':(4,5,6),'hi':(5,6,7),'mix':(4,5,6,7),'full':(5,6)}[which]
    targets=tuple(map(int,os.environ.get('TARGET',''.join(map(str,deg))))) if int(ell)>0 else ()
    fit(Bank(deg,targets,int(ell)),A,name,int(steps))
