"""Per-edge conditional frame Gram matrix matching two adjacent triangular marginals."""
from solver import *
def second(C,G,H,cones,obj,full):
    PSD=Lin();eq=Lin();offset=len(obj);block=[]
    # Opposite joint support with the edge product.
    for p,(i,j,k,l) in C.hinge.items():
        s=C.atom[p];ne=len(s)
        o=C.pid[edge(k,l)];r=C.atom[o];nr=len(r)
        u,v=np.indices((ne,nr)).reshape(2,-1)
        allowed=((s[u]+r[v]<=1.03200001)|(s[u]<=.501)|(r[v]<=.501))&((r[v]<=.515)|((s[u]>=.478)&(s[u]<=.53)))
        u=u[allowed];v=v[allowed];cols=offset+np.arange(len(u));offset+=len(u)
        row=eq.row(np.zeros(ne));eq.add(row+u,cols,1);eq.add(row+np.arange(ne),C.ids[p],-1)
        row=eq.row(np.zeros(nr));eq.add(row+v,cols,1);eq.add(row+np.arange(nr),C.ids[o],-1)
        if p==next(iter(C.hinge)):nstart=cols[0]
    nstop=offset
    start=len(obj)
    def loc(x,y):
        return min(x,y)+max(x,y)*(max(x,y)+1)//2
    C.cross={}
    for p,(i,j,k,l) in C.hinge.items():
        s=C.atom[p];ne=len(s);o=C.pid[edge(k,l)];r=C.atom[o];nr=len(r)
        u,v=np.indices((ne,nr)).reshape(2,-1)
        allowed=((s[u]+r[v]<=1.03200001)|(s[u]<=.501)|(r[v]<=.501))&((r[v]<=.515)|((s[u]>=.478)&(s[u]<=.53)))
        u=u[allowed];v=v[allowed];cols=start+np.arange(len(u));start+=len(u)
        one=7 if full else 3;bands=1 if full else 3
        size=one*(one+1)//2;d=size*bands
        row=PSD.row(np.zeros(d*ne));block.extend([one]*bands*ne)
        for a in range(bands):PSD.add(row+a*size+d*np.arange(ne),C.ids[p],1.)
        for side,z in enumerate([k,l]):
            f,a,b,c=C.face(i,j,z);X=C.faceatom[f];ids=C.ids[C.n+f];Y=frame(X,a,b,c,1-2*side)
            for x in range(3):
                root=row+(0 if full else x*size)+d*C.xyz[:,c]
                u0=1+3*side+x if full else 1+side
                PSD.add(root+loc(0,u0),ids,np.sqrt(2)*Y[:,x])
                for y in range(x+1) if full else [x]:
                    u1=1+3*side+y if full else u0
                    PSD.add(root+loc(u1,u0),ids,(1 if y==x else np.sqrt(2))*Y[:,x]*Y[:,y])
        off=row+(0 if full else size*2)+loc(3 if full else 1,6 if full else 2)
        PSD.add(off+d*u,cols,np.sqrt(2)*r[v])
        for x in range(3):
            for y in range(3) if full else [x]:
                if x==y==2:continue
                vv=offset+np.arange(ne);offset+=ne
                C.cross[p,x,y]=vv
                u0=row+(loc(1+x,4+y) if full else size*x+loc(1,2))
                PSD.add(u0+d*np.arange(ne),vv,1.)
                if x==y:PSD.add(off+d*np.arange(ne),vv,-1.)
    B=PSD.make(offset)
    G=sp.vstack([sp.hstack([G,sp.csc_matrix((len(H),offset-len(obj)))]),eq.make(offset),sp.hstack([sp.csc_matrix((nstop-nstart,nstart)),-sp.eye(nstop-nstart),sp.csc_matrix((nstop-nstart,offset-nstop))]),-B],format='csc')
    H=np.r_[H,eq.rhs,np.zeros(nstop-nstart),PSD.rhs]
    return G,H,cones+[cl.ZeroConeT(len(eq.rhs)),cl.NonnegativeConeT(nstop-nstart)]+[cl.PSDTriangleConeT(m) for m in block],np.r_[obj,np.zeros(offset-len(obj))]
