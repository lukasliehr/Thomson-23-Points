"""Experimental hull SDP. Known Gram entries from triangles and edge frames."""
import os,sys,math,json,time
from pathlib import Path
src=Path(__file__).resolve().parent
if (src/'probe.py').exists(): old=src
else: old=src.parent/'maps'
sys.path.insert(0,str(old))
from marginals import *
from itertools import combinations
from scipy.special import sph_harm_y
from numpy.polynomial.chebyshev import chebvander
from numpy.polynomial.legendre import legvander
A0,B0,C0=.3122,.808,.81
def edge(i,j):return tuple(sorted((i,j)))
def key(i,j,k):return tuple(sorted((i,j,k)))
def tri(t):
    x,y,z=t.T
    D=1+2*x*y*z-x*x-y*y-z*z
    co=3-x*x-y*y-z*z+2*(x*y+y*z+z*x-x-y-z)
    return (D>0)&(D-C0**2*co>=-1.e-13)
def frame(T,a,b,c,sgn):
    # T[:,a] product opposite vertex a, a,b identify edge endpoints.
    s=T[:,c];u=T[:,b];v=T[:,a]
    x=(u+v)/np.sqrt(2+2*s);y=(u-v)/np.sqrt(2-2*s)
    z=sgn*np.sqrt(1-x*x-y*y)
    return np.array([x,y,z]).T
def harm(F,d):
    if d==1:return F
    x,y,z=F.T
    theta=np.arccos(z);phi=np.arctan2(y,x)
    v=sph_harm_y(d,np.arange(d+1)[None,:],theta[:,None],phi[:,None])*np.sqrt(4*np.pi/(2*d+1))
    v[:,1:]*=np.sqrt(2)
    return np.c_[v.real,v[:,1:].imag]
def projectors(perms,M):
    I=np.eye(M[0].shape[0]);g=M[1] if len(M)>1 else I;h=M[2] if len(M)>2 else I
    if len(perms)==6:
        h=next(x for x in M[1:] if np.array_equal(x.T,x))
        r=next(x for x in M[1:] if not np.array_equal(x.T,x))
        g=(2.*(I+r+r.T)/3.)-I
    ans=[]
    for a in [1,-1]:
        for b in [1,-1]:
            P=(I+a*g)@(I+b*h)/4
            V=[]
            for row in P:
                u=row.copy()
                for v in V:u-=v.dot(u)*v
                if np.linalg.norm(u)>1.e-8:V.append(u/np.linalg.norm(u))
            if V:ans.append(np.array(V).T)
    return ans
class Chart:
 def __init__(self,idx):
    self.idx=idx
    d=src/f'hull-{idx}.json'
    if not d.exists():d=src.parent/'targets'/f'hull-{idx}.json'
    self.data=data=json.loads(d.read_text())
    A=adj(data['graph6'].encode());p=data['local_to_graph6'];A=A[p,:][:,p];self.A=A
    self.perms=perms=matching(A,A)
    def orbitize(X):
        X=set(X);Y=[]
        while X:
            x=min(X); y=sorted({tuple(sorted(p[i] for i in x)) for p in perms})
            X.difference_update(y);Y.append(y)
        return Y
    self.pairs=orbitize(combinations(range(N),2))
    self.pid={s:k for k,o in enumerate(self.pairs) for s in o}
    self.verts=orbitize((i,) for i in range(N))
    self.vid={s[0]:k for k,o in enumerate(self.verts) for s in o}
    self.faces=orbitize(key(*t) for t in data['chart']['faces'])
    self.fid={s:k for k,o in enumerate(self.faces) for s in o}
    self.hinge={self.pid[i,j]:(i,j,k,l) for i,j,k,l in data['chart']['hinges'] if (i,j)==self.pairs[self.pid[i,j]][0]}
    bounds={(x,y):(i/1e9,j/1e9) for x,y,i,j in data['product_bounds_e9']}
    self.bound=[bounds[o[0]] for o in self.pairs]
    self.Vs=projectors(perms,[np.eye(N)[np.array(g)] for g in perms])
    self.mat=np.zeros((len(self.pairs),N,N))
    for p,o in enumerate(self.pairs):
        for i,j in o:self.mat[p,i,j]=self.mat[p,j,i]=1
 def face(self,i,j,k):
    f=self.fid[key(i,j,k)];t=self.faces[f][0]
    for g in self.perms:
        b=[g[v] for v in t]
        if sorted(b)==list(key(i,j,k)):return (f,b.index(i),b.index(j),b.index(k))
    raise RuntimeError()
 def grid(self,ne,nn):
    self.atom=[np.linspace(l,h,ne if p in self.hinge else nn) for p,(l,h) in enumerate(self.bound)]
    xyz=np.indices((ne,ne,ne)).reshape(3,-1).T
    t=np.linspace(A0,B0,ne)[xyz]
    xyz=xyz[tri(t)]
    self.xyz=xyz
    self.faceatom=[np.linspace(A0,B0,ne)[xyz]]*len(self.faces)
    self.update()
 def update(self):
    self.n=len(self.pairs);self.f=len(self.faces)
    self.length=list(map(len,self.atom+self.faceatom))
    self.off=np.cumsum([0]+self.length)
    self.N=self.off[-1]
    self.ids=[np.arange(l,h) for l,h in zip(self.off,self.off[1:])]
class Lin:
 def __init__(self):
    self.A=[];self.B=[];self.C=[];self.rhs=[]
 def row(self,b):
    s=len(self.rhs);self.rhs.extend(b);return s
 def add(self,r,c,x):
    r,c,x=np.broadcast_arrays(r,c,x)
    self.A.append(r.ravel());self.B.append(c.ravel());self.C.append(x.ravel())
 def make(self,n):
    return sp.coo_matrix((np.concatenate(self.C),(np.concatenate(self.A),np.concatenate(self.B))),shape=(len(self.rhs),n)).tocsc()
 def block(self,r,c,x):
    self.add(np.arange(r,r+x.shape[0])[:,None],c[None,:],x)
def solve(C,ell=6,frameorder=1,kernelq=0,mode=0,return_data=False):
    st=time.monotonic();eq=Lin();ineq=Lin();PSD=Lin();sizes=[]
    pp=C.n;nv=len(C.verts);npair=C.off[pp]
    t=np.concatenate(C.atom)
    agg=sp.coo_matrix((np.ones(npair),(np.repeat(np.arange(pp),C.length[:pp]),np.arange(npair))),shape=(pp,npair)).tocsc()
    v=np.repeat(list(map(len,C.pairs)),C.length[:pp])
    obj=np.r_[v/np.sqrt(2-2*t),np.zeros(C.N-npair)]
    eq.row(np.ones(pp)); eq.add(np.repeat(np.arange(pp),C.length[:pp]),np.arange(npair),1.)
    ag=eq.row([2*np.pi*len(o) for o in C.verts])
    for f,o in enumerate(C.faces):
        X=C.faceatom[f]; ids=C.ids[pp+f]; tri0=o[0]
        if kernelq>0:eq.add(eq.row([1.]),ids,1.)
        for k,r in enumerate(tri0):
            p=C.pid[tuple(j for j in tri0 if j!=r)]
            u,v,w=np.roll(X,-k,axis=1).T
            alpha=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
            eq.add(ag+C.vid[r],ids,len(o)*alpha)
            if kernelq==0:
                row=eq.row(np.zeros(len(C.atom[p])))
                eq.add(row+C.xyz[:,k],ids,1.);eq.add(row+np.arange(len(C.atom[p])),C.ids[p],-1.)
            else:
                row=eq.row(np.zeros(kernelq))
                eq.block(row,ids,chebvander((u-.56)/.26,kernelq).T[1:])
                eq.block(row,C.ids[p],-chebvander((C.atom[p]-.56)/.26,kernelq).T[1:])
    for p,(i,j,k,l) in C.hinge.items():
        s=C.atom[p];ids=C.ids[p]
        if kernelq==0:r=ineq.row(np.zeros(len(s)))
        else:r=ineq.row(np.zeros(kernelq+1))
        for z in [k,l]:
            f,a,b,c=C.face(i,j,z);X=C.faceatom[f];cols=C.ids[pp+f]
            u,v,w=X[:,c],X[:,a],X[:,b]
            J=(1+u-v-w)/np.sqrt(1-u*u-v*v-w*w+2*u*v*w)
            if kernelq==0:ineq.add(r+C.xyz[:,c],cols,-J)
            else:
                xx=(u-A0)/(B0-A0)
                V=np.array([math.comb(kernelq,j)*xx**j*(1-xx)**(kernelq-j) for j in range(kernelq+1)])
                ineq.block(r,cols,-J*V)
        for d in range(1,frameorder+1):
            # Equivalent to the covariance constraint for opposite vertices and their hinge-frame coordinates.
            ns=2*d+1
            q=C.pid[edge(k,l)]
            sz=ns+2;sizes.append(sz)
            jj,ii=np.tril_indices(sz)
            row=PSD.row((ii==jj).astype(float))
            PSD.add(row+len(ii)-2,C.ids[q],np.sqrt(2)*legvander(C.atom[q],d)[:,d])
            for side,z in enumerate([k,l]):
                f,a,b,c=C.face(i,j,z);X=C.faceatom[f];cols=C.ids[pp+f]
                R=harm(frame(X,a,b,c,1-2*side),d)
                PSD.block(row+(ns+side)*(ns+side+1)//2,cols,np.sqrt(2)*R.T)
    Aeq=eq.make(C.N);Aineq=ineq.make(C.N)
    cons=[Aeq,Aineq,-sp.eye(C.N,format='csc')];rhs=[np.array(eq.rhs),np.array(ineq.rhs),np.zeros(C.N)]
    cones=[cl.ZeroConeT(Aeq.shape[0]),cl.NonnegativeConeT(Aineq.shape[0]),cl.NonnegativeConeT(C.N)]
    for d in range(1,ell+1):
        for V in C.Vs:
            m=V.shape[1]; jj,ii=np.tril_indices(m)
            R=(V.T@C.mat@V)[:,ii,jj].T*np.where(jj==ii,1.,np.sqrt(2.))[:,None]
            R[abs(R)<1e-8]=0
            rz=-sp.csc_matrix(R)@(agg@sp.diags(legvander(t,d)[:,d]))
            cons.append(sp.hstack([rz,sp.csc_matrix((len(ii),C.N-npair))],format='csc'));rhs.append((ii==jj).astype(float))
            cones.append(cl.PSDTriangleConeT(m))
    if sizes:
        cons.append(-PSD.make(C.N));rhs.append(np.array(PSD.rhs)); cones.extend(cl.PSDTriangleConeT(k) for k in sizes)
    G=sp.vstack(cons,format='csc');H=np.concatenate(rhs)
    selected=mode
    if mode>=2000:
        from second import second
        G,H,cones,obj=second(C,G,H,cones,obj,int(mode>=3000))
        mode%=1000
    if mode>=1000:
        from condition import condition
        G,H,cones,obj=condition(C,G,H,cones,obj,mode)
        mode-=1000
    if mode in (90,91):
        from joint import star
        G,H,cones,obj=star(C,G,H,cones,obj,mode-89)
        mode=0
    if mode>=6 and mode<10:
        from pole import polar
        G,H,cones,obj=polar(C,G,H,cones,obj,mode-5)
        mode=0
    if mode>=10:
        from hinge import attach
        G,H,cones,obj=attach(C,G,H,cones,obj,mode)
    elif mode>=3:
        from closure import local
        G,H,cones,obj=local(C,G,H,cones,obj,mode-2)
    elif mode:
        from lift import lift
        G,H,cones,obj=lift(C,G,H,cones,obj,mode)
    cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-8;cfg.tol_gap_rel=1.e-9;cfg.tol_feas=1.e-9
    cfg.chordal_decomposition_enable=False
    print('model',C.idx,ell,frameorder,kernelq,selected,G.shape,G.nnz,flush=True)
    res=cl.DefaultSolver(sp.csc_matrix((len(obj),len(obj))),obj,G,H,cones,cfg).solve()
    print('pilot',C.idx,ell,frameorder,kernelq,selected,str(res.status),res.iterations,'margin',round(float(res.obj_val-U),9),'secs',round(time.monotonic()-st,2),flush=True)
    if return_data:return locals()
    return res
if __name__=='__main__':
    idx,ne,nn,order,q,mode=map(int,sys.argv[1:7]);C=Chart(idx);C.grid(ne,nn)
    res=solve(C,6,order,q,mode)
