"""Numerical covariance centering at a reference configuration with the branch constraints."""
from crownspeed import *
import metricbase as cov
from scipy.optimize import minimize as fit_sphere
home=center.copy()
def constrained(X):
    C0=np.loadtxt(base/'candidate/reference.txt')
    V=C0[np.argsort(perm)]
    V/=np.linalg.norm(V,axis=1)[:,None]
    assert np.max(np.abs((V@V.T)[I[E],J[E]]-home))<1.e-10
    q=np.tile([-1.,.5264],(253,1));q[E]=X/1024.
    def fun(t):
       z=t.reshape(23,3)
       r=np.linalg.norm(z,axis=1)
       u=z/r[:,None];G=u@u.T
       a=G[I,J];w=np.maximum(.00001,2-2*a)**(-.5)
       d=a-np.clip(a,q[:,0],q[:,1])
       v=w**3+2*rate*d
       m=np.zeros_like(G);m[I,J]=m[J,I]=v
       B=m@u
       return w.sum()+rate*d@d,((B-u*(u*B).sum(1)[:,None])/r[:,None]).ravel()
    for rate in [5.,50.,500.]:
        result=fit_sphere(fun,V.ravel(),jac=True,method='L-BFGS-B',options={'ftol':1.e-13,'maxiter':300})
        V=result.x.reshape(23,3)
        V/=np.linalg.norm(V,axis=1)[:,None]
    return (V@V.T)[I[E],J[E]],result.fun-U
def modify(x,target,hold=True):
    y=x.copy()
    center[:]=target
    mu[:]=center[D]
    alpha[:]=cov.angles(mu)
    corr[:]=(np.bincount(F.ravel(),weights=alpha.ravel())-2*np.pi)/dgs
    old=jac.copy();jac[:]=cov.gradients(mu)
    AA.fill(0.)
    for i in range(3):np.add.at(AA,(F[:,i,None],D),jac[:,i])
    if hold:y[-378:]+=(old-jac).ravel()
    return y
def probe(name,p):
    X=np.fromfile(f"mtree/{name}/root","<i4").reshape((63,2))
    q=Quick(X)
    x=np.load(f"mtree/{name}/n.npy")
    target,energy=constrained(X)
    print('primal',name,p,energy,'range',np.min(target-home),np.max(target-home),flush=True)
    y=modify(x,(1-p)*home+p*target)
    for k in range(3):
       y=refine(q,y,5)
       raw,w,d,ret=classify(q,y,False,35)
       print('loop',name,p,k,round(raw,7),ret,round(time.process_time(),2),flush=True)
       np.save(f"fits/{name}_pv{p}.npy",y)
if __name__=='__main__':
    os.environ.update(dict(H='45',B='18',G='82',ITS='.84'))
    probe(sys.argv[1],float(sys.argv[2]))
