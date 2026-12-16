"""Numerical pilot of a link statistic. Run in valence with degrees and threepoint as siblings."""
import numpy as np,sys,time,os
from pathlib import Path
sys.path.insert(0,'../degrees')
from search import Strong
import refine
import dense

class Link(Strong):
    def __init__(self,N,d,cut,a=.37,b=.744,D=9,G=10,F=7,H=12,Z=16,ex=1,ep=1):
        self.theta=a;self.cut=cut
        super().__init__(N,d,a,b,D,G,F,H,Z,1,ex,ep)
        self.w0=self.w.copy(); self.u=self.n
        self.n+=1;self.diag=np.r_[self.diag,0.]
        self.args=np.array([N,d,a,b,D,G,F,H,Z,1,ex,ep])
    def data(self,P,arr):
        A,b=super().data(P,arr)
        if P==0:
            t=self.coordinates(P,arr)[2]
            A[:,-1]=self.cut/self.w[0]-(t>=self.theta)
        return A,b
    def solve(self,sets,reg=1e-4):
        mats=[self.data(i,a) for i,a in enumerate(sets)]
        A=np.vstack([M[0] for M in mats]); b=np.hstack([M[1] for M in mats])
        scale=sum(self.w)
        A[:,:3]-=A[:,3:4]*(self.w[:3]/self.w[3])
        A[:,1:4]=A[:,:3].copy(); A[:,0]=1.
        A+=reg/self.w.sum()*self.diag[None,:]
        aux=np.eye(self.n)[4:self.L,:]*.001
        A=np.vstack([A,aux,-aux])
        bb=np.r_[b,np.ones(2*len(aux))*.001]
        x,z,it,gap,err,bd=dense.solve(-A,bb,self.nk,self.Z-self.typed+1,tol=8.e-10,verbose=False)
        dual=np.split(scale*z[:len(b)],np.cumsum([len(z) for z in sets])[:-1])
        x[:4]=x[0]+np.r_[x[1:4],-x[1:4]@self.w[:3]/self.w[3]]+reg/scale*(self.diag@x)
        return x,dual

def first(m,x,a,rng,it=1,final=False):
    x0=x.copy(); x0[-1]=0
    ev=refine.Eval(m,0,x0)
    size=40000 if final else 5000
    q=rng.uniform(size=(size,3)); edge=rng.uniform(size=q.shape)<.3
    q[edge]=rng.integers(0,2,size=edge.sum())
    Y0=ev.triple(q)
    Y0=Y0[Y0[:,2]<=m.b+1e-12]
    low=[];bad=[]
    ind=2+2*(3+22)
    for isedge in (False,True):
        Y=Y0[(Y0[:,2]>=m.theta)==isedge]
        V,U=ev.run(Y,0)
        J=V.argsort()[:(2500 if final else 350)]
        Z=ev.triple(a)
        Z=np.vstack([Y[J],Z[(Z[:,2]>=m.theta)==isedge],Y[:100]])
        ev.par[ind+2]=2 if isedge else -2
        V,U=ev.run(Z,45 if final else 25)
        ev.par[ind+2]=0
        U[:,2]=np.maximum(m.theta+1e-10,U[:,2]) if isedge else np.minimum(m.theta-1e-10,U[:,2])
        U[:,:2].sort(axis=1)
        J=V.argsort()
        _,ii=np.unique(np.round(U[J],5),axis=0,return_index=True)
        J=J[np.sort(ii)[:350]]
        q=ev.packed(U[J])
        A,b=m.data(0,q); act=b-A@x
        low.append(min(act.min(),0))
        bad.append(q[np.argsort(act)[:80][act[np.argsort(act)[:80]]<-1e-9]])
    return min(low),np.vstack(bad)
def run(d,cut,steps,ex):
    m=Link(18,d,cut,ex=ex,ep=ex)
    S=[m.initial(p,1350 if p==3 else 670) for p in range(4)]
    rng=np.random.default_rng(42); best=0
    for i in range(steps):
        st=time.time()
        x,dual=m.solve(S)
        ret=[first(m,x,S[0],rng,i,i==steps-1)]+[refine.screen(m,p,x,S[p],rng,i,i==steps-1) for p in range(1,4)]
        loss=np.array([v[0] for v in ret])*m.w
        bound=m.w@x[:4]+sum(loss)
        print(d,cut,i,round(time.time()-st,2),'raw',round(m.w@x[:4],7),'corrected',round(bound,7),'mult',round(x[-1],6),loss,flush=True)
        if bound>best:
            best=bound; np.savez(f'link{d}_{cut}_{ex}.npz',x=x,args=m.args,loss=loss,cut=cut)
        T=[]
        for p,a in enumerate(S):
            keep=np.ones(len(a),bool)
            if i%5==4 or len(a)>3000:
                keep=dual[p]>.00002; keep[:200]=True
                keep[np.argsort(-dual[p])[:[400,650,550,750][p]]]=True
            T.append(np.vstack([a[keep],ret[p][1]]))
        S=T
        if bound>120.087 or i>=10 and m.w@x[:4]<120.0844:break
if __name__=='__main__':run(*map(int,sys.argv[1:]))
