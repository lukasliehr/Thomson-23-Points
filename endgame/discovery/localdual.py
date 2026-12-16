"""Necessary Hessian test for a direct complete hinge comparison."""
from model import *
from scipy.special import eval_legendre
from scipy.linalg import block_diag
from numpy.polynomial.legendre import Legendre
def blocks(L):
    X=np.loadtxt(ROOT/'candidate/reference.txt')
    X/=np.linalg.norm(X,axis=1)[:,None]
    G=X@X.T
    z=[]
    for l in range(1,L+1):
        H=eval_legendre(l,G)
        for V in zonal():
            d,U=np.linalg.eigh(V.T@H@V)
            W=V@U[:,d<1e-8]
            if W.shape[1]:z.append((l,W))
    return z
def decomp():
    orbit2=[]
    for p in range(37,48):
        i,j=porg[p][0];k=nxt[i,j];l=nxt[j,i];opp=edge(k,l)
        keys=[p,edge(i,k),edge(j,k),edge(i,l),edge(j,l)]
        fdata=[]
        for a,b,c in [(0,1,2),(0,3,4)]:
            v=k if b==1 else l
            f,idx=facepos(i,j,v)
            v0=np.argsort(idx)
            ax=np.array((c,b,a))[v0]
            I=idx[2]
            assert [keys[v1] for v1 in ax]==opposite(faces[f])
            fdata.append((f,ax,I,vid[v]))
        orbit2.append((p,keys,opp,fdata))
    return orbit2
def opp(x):
    s,u,v,w,z=x
    def D(u,v):return np.sqrt(1+2*s*u*v-s*s-u*u-v*v)
    return (u*w+v*z-s*(u*z+v*w)-D(u,v)*D(w,z))/(1-s*s)
def ang(x):
    s,u,v=x
    return np.arccos((s-u*v)/np.sqrt((1-u*u)*(1-v*v)))
def hess(f,x):
    d=len(x)
    h=1e-5
    def diff(g,x):
        return np.array([g(x+u).imag/1e-16 for u in 1j*1e-16*np.eye(d)])
    return diff(f,x),np.array([(diff(f,x+u)-diff(f,x-u))/(2*h) for u in h*np.eye(d)])
def mon(D):
    return [t for d in range(1,D+1) for t in itertools.product(range(d+1),repeat=3) if sum(t)==d]
def tri_deg(Y,n):
    ii,jj=np.tril_indices(n)
    return Y[ii,jj]*np.where(ii==jj,1.,np.sqrt(2.))[:,None]
class Direct:
    def __init__(self,L,D=2):
        self.L=L
        self.D=D
        self.exps=mon(D)
        self.shape=7*2*len(self.exps)
        self.asl=slice(self.shape,self.shape+5)
        self.start=self.asl.stop
        self.meta=[]
        for l,V in blocks(L):
            n=V.shape[1];m=n*(n+1)//2
            self.meta.append((l,V,slice(self.start,self.start+m)))
            self.start+=m
        # coefficient 0 for potential, 1 for margin
        self.size=self.start
        self.coef=np.zeros((48,L,self.size+2))
        for p,O in enumerate(porg):
            for l,V,ii in self.meta:
                n=V.shape[1]
                W=sum(np.outer(V[i],V[j])+np.outer(V[j],V[i]) for i,j in O)/len(O)
                i,j=np.tril_indices(n)
                self.coef[p,l-1,ii]=-W[i,j]*np.where(i==j,1.,np.sqrt(2.))
        self.records=decomp()
        self.ind=[p for p in range(37) if p not in [h[2] for h in self.records]]
        self.jac=[];self.psd=[]
    def pair(self,p,x):
        y=legvander(x,self.L)[0,1:]@self.coef[p]
        y[-2]=(2-2*x)**(-.5)
        y[-1]=-(x-center[p])**2
        return y
    def hinge(self,record,x):
        p,keys,o,fs=record
        y=self.pair(p,x[0])+self.pair(o,opp(x))
        for (f,ax,k,vertex) in fs:
            r=x[ax]
            y[self.asl.start+vertex]+=ang(np.roll(r,-k))
            d=r-center[opposite(faces[f])]
            val=np.array([np.prod(d**b) for b in self.exps])
            for i in range(2):
                start=(2*f+i)*len(self.exps)
                y[start:start+len(self.exps)]+=(int(k==i)-int(k==2))*val
        return y
    def setup(self):
        for p in self.ind:
            g,H=hess(lambda u:self.pair(p,u[0]),np.array([center[p]]))
            self.jac.extend(g)
            self.psd.append(H)
        for rec in self.records:
            p,keys,o,fs=rec
            x=center[keys]
            assert abs(opp(x)-center[o])<1e-12
            g,H=hess(lambda x:self.hinge(rec,x),x)
            self.jac.extend(g)
            self.psd.append(H)
    def solve(self):
        n=self.size+1
        m=sum(len(z)==1 for z in self.psd)
        A=np.array(self.jac[1:]);A[:, -1]=0.
        eq=[A]
        cone=[cl.ZeroConeT(len(A))]
        # Hessian slacks
        eq.append(-np.stack(self.psd[:m])[:,0,0,:]);cone.append(cl.NonnegativeConeT(m))
        for H in self.psd[m:]:
            eq.append(-tri_deg(H,len(H)))
            cone.append(cl.PSDTriangleConeT(len(H)))
        for l,V,i in self.meta:
            p=V.shape[1]
            eq.append(-np.eye(n+1)[i]);cone.append(cl.PSDTriangleConeT(p))
        flat=np.concatenate(eq)
        rhs=-flat[:,-2]
        mat=flat[:,[*range(self.size),-1]]
        obj=-np.eye(n)[-1]
        cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
        cfg.tol_gap_abs=1.e-9;cfg.tol_gap_rel=1.e-10;cfg.tol_feas=1.e-10
        res=cl.DefaultSolver(sp.eye(n,format='csc')*1.e-9,obj,sp.csc_matrix(mat),rhs,cone,cfg).solve()
        print('Hessian',self.L,self.D,mat.shape,res.status,res.iterations,res.x[-1],np.linalg.norm(res.x))
        return res
if __name__=='__main__':
    for l in (2,3,4,5,6,7,8,9,10):
        d=Direct(l);d.setup();d.solve()
