"""Train a single degree-aware angular potential with shared edge transfers."""
import os,sys,time,json
from pathlib import Path
root=Path(os.environ.get('src',Path(__file__).resolve().parents[1]))
sys.path.insert(0,str(root/'maps'))
sys.path.insert(0,str(root/'faces'))
sys.path.insert(0,str(root/'references/study/zonal'))
from probe import *
from itertools import combinations_with_replacement,combinations,permutations
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
import faceLP
faceLP.b=.808
faceLP.c=.81
types=tuple(table_types(.3122,.53,.808,.338,.515))
triu=np.triu_indices(23,1)
E=np.flatnonzero
sc=10**12
D=np.linspace(.3122,.808,20)
def base(x,n=6):return np.polynomial.chebyshev.chebvander((x-.56)/.26,n)
def edge_data(A,degrees):
    deg=A.sum(1) if degrees[0]!=0 else np.zeros(len(A),int)
    classes=list(combinations_with_replacement(degrees,3))
    pairs=list(combinations_with_replacement(degrees,2))
    eid={k:i for i,k in enumerate(pairs)}
    did={k:i for i,k in enumerate(degrees)}
    faces=np.zeros(len(classes),int)
    inc=np.zeros((253,2),int)
    edges=np.flatnonzero(A[triu])
    assert len(edges)==63
    for p in edges:
        i,j=I[p],J[p]
        k,l=np.flatnonzero(A[i]*A[j])
        c=eid[tuple(sorted([deg[i],deg[j]]))]
        inc[p]=[c*len(degrees)+did[deg[k]],c*len(degrees)+did[deg[l]]]
        for t in (k,l):faces[classes.index(tuple(sorted([deg[i],deg[j],deg[t]])))]+=1
    assert np.all(faces%3==0)
    return edges,inc,faces//3
def graph(name):
    for line in (root/'maps'/(name+'.g6')).read_bytes().splitlines():yield adj(line)
def Hbasis(S):
    x=(.808-S)/.4958
    return np.stack([np.ones_like(S),x,x*x,x**4,x**7,x**10],-1)
def diag(A,degrees):
    edges=np.flatnonzero(A[triu])
    idx=np.zeros_like(A,dtype='i')
    idx[I,J]=np.arange(253)
    m=np.array([idx[tuple(np.flatnonzero(A[I[i]]*A[J[i]]))] for i in edges])
    assert np.all(A[triu][m]==0)
    pairs=list(combinations_with_replacement(degrees,2))
    inc=np.zeros((253,len(pairs)))
    deg=A.sum(1)
    for k,i in zip(m,edges):
        p=pairs.index(tuple(sorted((deg[I[i]],deg[J[i]]))))
        inc[k,p]+=1
    return inc
def oppbasis(t):
    # Taylor through degree five centered at zero.
    return np.stack([-np.sqrt(2.)*(1+u*(.5+u*(-.125+u*(.0625+u*(-5/128+u*(7/256)))))) for u in (t,-t)],-1)
def source():
    d=json.loads((root/'faces/shared.json').read_text())
    return np.array(d['F'])/sc,np.array(d['H'])/sc
class Train:
 def __init__(self,degrees,graphs):
    self.degrees=degrees
    self.classes=list(combinations_with_replacement(degrees,3))
    self.pairs=list(combinations_with_replacement(degrees,2))
    self.t=len(self.classes); self.n=len(degrees);self.np=len(self.pairs)
    self.h=6
    self.nb=self.np*self.n
    self.off=self.n+(self.h+2)*self.np
    self.nx=self.off+6*self.nb
    self.frames=[]
    for a,b,c in self.classes:
        dd=np.array([a,b,c])
        ai=np.array([degrees.index(t) for t in dd])
        pi=np.array([self.pairs.index(tuple(sorted(np.delete(dd,i)))) for i in range(3)])
        qi=pi*self.n+ai
        self.frames.append((dd,ai,pi,qi))
    self.graphs=graphs
    self.weights=np.zeros(self.t)
    for A in graphs:self.weights+=edge_data(A,degrees)[2]
    self.weights/=len(graphs)
    print('types',list(zip(self.classes,self.weights)),flush=True)
 def matrix(self,p,frame):
    dd,ai,pi,qi=frame
    u,v,w=[np.roll(p,i,axis=1) for i in range(3)]
    ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
    V=base(p)[:,:,1:]
    J=(1+2*p-p.sum(1)[:,None])/np.sqrt(1-(p*p).sum(1)+2*p.prod(1))[:,None]
    W=Hbasis(p)*J[:,:,None]
    A=np.zeros((len(p),self.nx))
    for k in range(3):
        A[:,ai[k]]+=ang[:,k]-(23*np.pi/63 if dd[k]==0 else 2*np.pi/dd[k])
        j=self.n+pi[k]*self.h
        A[:,j:j+self.h]-=W[:,k]
        j=self.off+qi[k]*6
        A[:,j:j+6]-=V[:,k]
    for k in range(3):
        j=self.off-2*self.np+2*pi[k]
        A[:,j]+=(v[:,k]+w[:,k])/np.sqrt(2+2*u[:,k])
        A[:,j+1]+=np.sqrt(1-(p*p).sum(1)+2*p.prod(1))/np.sqrt(1-u[:,k]**2)

    return A
 def init(self):
    F,H=source()
    x=np.zeros(self.nx)
    x[:self.n]=.55
    from scipy.optimize import nnls
    y=nnls(Hbasis(D),base(D)@H)[0]
    x[self.n:self.off-2*self.np]=np.tile(y,self.np)*.55
    x[self.off:]=np.tile(F[1:],self.nb)*.55
    return x
 def export(self,x,scores):
    return {'degrees':self.degrees,'lam':x[:self.n].tolist(),'opp':x[self.off-2*self.np:self.off].tolist(),'H':x[self.n:self.off-2*self.np].reshape(-1,self.h).tolist(),'B':x[self.off:].reshape(-1,6).tolist(),'floors':scores.tolist()}
@functools.lru_cache(None)
def libs():
    lib=ct.CDLL('./joint.so')
    lib.joint.argtypes=[ct.c_void_p]*4+[ct.c_double]
    lib.joint.restype=ct.c_double
    lib.minimize.argtypes=[ct.c_void_p]*2+[ct.c_int]*3+[ct.c_double,ct.c_int,ct.c_void_p]
    lib.minimize.restype=ct.c_double
    return lib
def proposal(A,C,steps=(148,280,370)):
    gr=np.ascontiguousarray(np.array(types,float)[domains(A,types)])
    F=np.empty((sum(RANKS),23))
    s=libs().minimize(gr.ctypes.data,F.ctypes.data,*steps,.025,3,C.ctypes.data)
    return F,s
def shifted(x,d,A):
    edges,inc,fr=edge_data(A,d)
    C=np.zeros((253,7))
    C[edges,1:]=x[inc[edges]].sum(1)
    return C,fr

def fit(T,path,steps=6):
    n=T.nx
    x=T.init()
    gs=T.graphs
    grid=T.n
    pref=[];init=[];edgev=base(D)[:,1:]
    scales=np.ones((sum(RANKS),23))
    scales[np.cumsum([0]+list(RANKS)[:-1])]=(.025/np.array([.55,.44,.329,.230,.139,.070]))[:,None]
    for A in gs:
        gr=np.ascontiguousarray(np.array(types,float)[domains(A,types)])
        pt=np.linspace(gr[:,0],gr[:,1],20).T
        sp=np.ascontiguousarray(2*np.polynomial.legendre.legvander(pt,6))
        b=-(2-2*pt)**-.5;sp[:,:,0]=b
        edges,inc,fr=edge_data(A,T.degrees)
        pref.append((edges,inc[edges],fr,sp,b,oppbasis(pt),diag(A,T.degrees)))
        C,_=shifted(x[T.off:].reshape(-1,6),T.degrees,A)
        F,s=proposal(A,C)
        init.append(F/scales)
    ff=np.array(init)
    scale=np.ones(n)*.006
    scale[:T.n]=.05
    scale[T.n:T.off]=.01
    scale[T.off:]=float(os.environ.get("BSCALE",".003"))
    if T.n==1:scale*=.33
    scale[:T.n]*=float(os.environ.get("LSCALE","1"))
    scale[T.off-2*T.np:T.off]=float(os.environ.get("OSCALE",".003"))
    from scipy.special import softmax
    from scipy.optimize import fmin_l_bfgs_b
    def grid(n):
        U=faceLP.grid(n)
        return np.vstack([U[:,k] for k in permutations(range(3))])
    U=grid(9)
    M=[T.matrix(U,fr) for fr in T.frames]
    V=[np.arange(len(U)) for m in M]
    bounds=[(-5,5) if i<T.n else (0,1.3) if i<T.off else (-.3,.3) for i in range(n)]
    bounds[T.off-2*T.np:T.off]=[(0,.3),(0,.3)]*T.np
    bounds=[(a/scale[i],b/scale[i]) for i,(a,b) in enumerate(bounds)]+[(None,None)]*ff.size
    mass=np.zeros((253,20));gradF=np.empty_like(ff)
    start=time.monotonic()
    P=np.r_[x/scale,ff.ravel()]
    active=[T.matrix(grid(5),fr) for fr in T.frames]
    for it in range(steps):
        if it in (1,3,5,7):
            U=grid({1:12,3:16,5:20,7:21}[it])
            M=[T.matrix(U,fr) for fr in T.frames]
        mu=[.0015,.0006,.00024,.00015,.00009,.00006,.00003,.00002][min(it,7)]
        x=P[:n]*scale
        CS=[]
        for i,m in enumerate(M):
            y=m@x
            u=np.argsort(y)[:240]
            u=np.r_[u,np.random.default_rng(42).integers(len(m),size=450)]
            if it>1 and it not in (3,5,7):u=np.r_[u,V[i][:100]]
            active[i]=np.vstack([active[i],m[u[:70]]])
            CS.append(np.vstack([m[u],active[i]]))
            V[i]=u
        def fun(P):
            x=P[:n]*scale
            f=np.ascontiguousarray(P[n:].reshape(ff.shape)*scales)
            B=x[T.off:].reshape(-1,6)
            grad=np.zeros(n);val=0.
            for i,(e,inc,fr,sp,b,Y,O) in enumerate(pref):
                sp[:,:,0]=b-np.einsum("pi,pji->pj",O@x[T.off-2*T.np:T.off].reshape(-1,2),Y)
                sp[e,:,0]-=B[inc].sum(1)@edgev.T
                v=libs().joint(f[i].ctypes.data,gradF[i].ctypes.data,sp.ctypes.data,mass.ctypes.data,mu)
                val+=v
                grad[T.off-2*T.np:T.off]-=(O.T@np.einsum("pj,pji->pi",mass,Y)).ravel()
                v1=mass[e]@edgev
                bb=np.zeros_like(B)
                np.add.at(bb,inc[:,0],v1)
                np.add.at(bb,inc[:,1],v1)
                grad[T.off:]-=bb.ravel()
            val/=len(gs);grad/=len(gs)
            for i,m in enumerate(CS):
                vv=m@x
                y=-vv
                mx=y.max();w=np.exp((y-mx)/(mu*.18))
                val+=T.weights[i]*(mx+mu*.18*np.log(w.sum()))
                grad-=T.weights[i]*(w@m)/w.sum()
            reg=.00001
            val+=reg*(x@x)
            grad+=2*reg*x
            return val,np.concatenate([grad*scale,(gradF*scales).ravel()/len(gs)])
        P,c,det=fmin_l_bfgs_b(fun,P,maxiter=280 if it<3 else 400,bounds=bounds,m=18,factr=1e6)
        x=P[:n]*scale
        full=np.array([(m@x).min() for m in M])
        short=np.array([(m@x).min() for m in CS])
        print(it,'secs',round(time.monotonic()-start,2),'score',-c,'viol',T.weights@(full-short),'lam',x[:T.n],'opp',x[T.off-2*T.np:T.off].round(5).tolist(),flush=True)
        Path(path+str(it)).write_text(json.dumps(T.export(x,full)))
        Path(path).write_text(json.dumps(T.export(x,full)))
        np.savez(path+'.npz',x=x,P=P)
if __name__=='__main__':
    family,name,d,n,steps=sys.argv[1:6]
    if family=='small':
        d=int(d);g=[A for A in graph(family) if sum(A.sum(1)==4)==d]
        degrees=(4,5,6)
    elif family=='min5':
        g=[A for A in graph(family) if A.sum(1).max()==int(d) and np.all((A@A)[A>0]==2)]
        degrees=tuple(range(5,int(d)+1))
    if os.environ.get("SHARED"):degrees=(0,)
    pick=np.random.default_rng(42).choice(len(g),size=int(n),replace=False)
    fit(Train(degrees,[g[j] for j in pick]),name,int(steps))
