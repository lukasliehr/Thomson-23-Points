"""Joint hinge, signed angle and graph PSD certificate pilot."""
from far import *
from scipy.linalg import qr
def tpack(H):
    n=len(H)
    ii,jj=np.tril_indices(n)
    return H[ii,jj]*np.where(ii==jj,1.,np.sqrt(2.))
class Whole(Direct):
    def __init__(self,L,D=1):
        super().__init__(L,D)
        self.ray=True
        self.B0=self.size
        self.size+=11*15
        self.theta=self.size
        self.size+=1
        self.coef=np.pad(self.coef,((0,0),(0,0),(0,self.size-self.B0)))
        self.mask=np.r_[[i for i in range(self.asl.start) if sum(self.exps[i%len(self.exps)])>=3],np.arange(self.asl.start,self.size),self.size,self.size+1].astype(int)
    def setup(self,w=.03,lo=.3122,ff=2.,angle=True,q=32,log=0.):
        super().setup()
        self.hh=self.psd[-11:];self.psd=self.psd[:-11]
        assert len(self.ind)==26
        self.gg=np.array(self.jac[26:]).reshape(11,5,-1)
        self.g0=np.array([self.hinge(r,center[r[1]]) for r in self.records])
        self.geqs=[]
        for k,r in enumerate(self.records):
            G=np.zeros((5,5,self.size+2))
            ii,jj=np.tril_indices(5)
            for a,(i,j) in enumerate(zip(ii,jj)):
                G[i,j,self.B0+k*15+a]=G[j,i,self.B0+k*15+a]=1 if i==j else 1/np.sqrt(2)
            self.geqs.append(G)
        mat=aggregate(self.geqs)
        self.A=zeros()
        if angle:mat[:,:,self.theta]+=2*self.A.T@self.A
        self.ss=reduce(mat)
        self.psd=fareqs(self,ff,lo,n=11)+self.psd[1:]
        n=len(self.psd)
        self.psd.extend(self.ss)
        self.psd.extend([H-G for H,G in zip(self.hh,self.geqs)])
        self.nm=n
        # exact antipodal derivative inequality and aggregate gradients.
        self.psd.insert(0,np.array(self.jac[0])[None,None,:]);self.nm+=1
        G=np.zeros((63,self.size+2))
        for k,F in enumerate(self.gg):
            for ix in transport0[k]:G[ix]+=F*len(porg[37+k])/6
        self.eq=np.r_[self.jac[1:26],G[[edges.index(porg[p][0]) for p in range(37,48)]]]
        self.eq[:,-1]=0.
        self.cuts=[]
        self.width=w
        self.log=log
        for k,r in enumerate(self.records):
            x0=center[r[1]]
            rng=np.random.default_rng(42+k)
            X=np.tile(x0,(q+32,1))
            X[:32]+=np.array(list(itertools.product([-1,1],repeat=5)))*w
            X[32:]+=rng.uniform(-1,1,(q,5))*w
            X=np.minimum(.808,X)
            X=np.maximum(.3122,X)
            E=np.array(list(itertools.product([-1.,0.,1.],repeat=5)))
            E=E[(abs(E).sum(1)>=1)&(abs(E).sum(1)<=2)]
            X=np.vstack([X,x0+w*E])
            self.cuts.append(self.eval(k,X))
    def eval(self,k,X):
        record=self.records[k]
        p,keys,o,fs=record
        x0=center[keys]
        x=X-x0
        if self.log:
            d=(1-x0)*(-np.log1p(-x/(1-x0)))
            d=self.log*d+(1-self.log)*x
        else:d=x.copy()
        y=np.zeros((len(X),self.size+2))
        for t,g in ((X[:,0],p),(opp(X.T),o)):
            y+=legvander(t,self.L)[:,1:]@self.coef[g]
            y[:,-2]+=(2-2*t)**-.5
            y[:,-1]-=(t-center[g])**2
        for f,ax,j,v in fs:
            r=X[:,ax]
            if self.D>=3:
                delta=x[:,ax]
                T=np.array([np.prod(delta**e,axis=1) for e in self.exps]).T
                for ii in range(2):
                    start=(2*f+ii)*len(self.exps)
                    y[:,start:start+len(self.exps)]+=(int(j==ii)-int(j==2))*T
            val=ang(np.roll(r.T,-j,axis=0))
            y[:,self.asl.start+v]+=val
            i0=np.roll(x0[ax],-j)
            dx=np.roll(d[:,ax],-j,axis=1)
            g=np.array([ang(i0+1j*1e-16*u).imag/1e-16 for u in np.eye(3)])
            dr=val-ang(i0)-dx@g
            y[:,self.theta]-=dr**2*sum(adj[rootv[v]])
        y-=self.g0[k]+d@self.gg[k]
        it,jt=np.tril_indices(5)
        y[:,self.B0+k*15:self.B0+k*15+15]-=.5*d[:,it]*d[:,jt]*np.where(it==jt,1,np.sqrt(2.))
        return y/np.sum(d*d,axis=1)[:,None]
    def solve(self,floor=False):
        t0=time.monotonic();n=self.size+1
        A=self.eq[:,self.mask[:-1]]
        piv=qr(A.T,mode='economic',pivoting=True)[2]
        rank=np.linalg.matrix_rank(A,tol=1.e-9)
        eq=[self.eq[piv[:rank]]]
        cone=[cl.ZeroConeT(rank)]
        m=self.nm
        non=-np.vstack([np.stack(self.psd[:m])[:,0,0,:],*self.cuts,np.eye(n+1)[self.theta]])
        eq.append(non);cone.append(cl.NonnegativeConeT(len(non)))
        for H in self.psd[m:]:
            eq.append(-tri_deg(H,len(H)))
            cone.append(cl.PSDTriangleConeT(len(H)))
        for l,V,i in self.meta:
            p=V.shape[1]
            eq.append(-np.eye(n+1)[i]);cone.append(cl.PSDTriangleConeT(p))
        flat=np.concatenate(eq)
        rhs=-flat[:,-2]
        mat=flat[:,np.r_[self.mask[:-2],-1]]
        n=mat.shape[1]
        obj=-np.eye(n)[-1]
        cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
        cfg.tol_gap_abs=1.e-8;cfg.tol_gap_rel=1.e-9;cfg.tol_feas=1.e-9
        reg=1.e-8
        res=cl.DefaultSolver(sp.diags([float(os.environ.get('REG','8.e-6')) if v<self.asl.start else reg for v in np.r_[self.mask[:-2],-1]],format='csc'),obj,sp.csc_matrix(mat),rhs,cone,cfg).solve()
        vals=np.zeros(self.size+2)
        vals[self.mask]=np.r_[res.x[:-1],1.,res.x[-1]]
        print('full',self.L,self.width,self.log,mat.shape,res.status,res.iterations,res.x[-1],res.x[-2],np.linalg.norm(res.x),'eq',np.max(abs(self.eq@vals)),time.monotonic()-t0,flush=True)
        return vals
if __name__=='__main__':
    L=int(sys.argv[1]); w=float(sys.argv[2]); log=float(sys.argv[3])
    d=Whole(L);d.setup(w,log=log);v=d.solve()
