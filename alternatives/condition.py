"""Finite conditional upper and lower bounds on opposite hinge coordinates."""
from solver import *
def condition(C,G,H,cones,obj,mode):
    eq=Lin();ine=Lin();offset=len(obj)
    for count,(p,(i,j,k,l)) in enumerate(C.hinge.items()):
        s=C.atom[p];ne=len(s)
        o=C.pid[edge(k,l)];r=C.atom[o];nr=len(r)
        u,v=np.indices((ne,nr)).reshape(2,-1)
        allowed=((s[u]+r[v]<=1.03200001)|(s[u]<=.501)|(r[v]<=.501))&((r[v]<=.515)|((s[u]>=.478)&(s[u]<=.53)))
        u=u[allowed];v=v[allowed];cols=offset+np.arange(len(u));offset+=len(u)
        row=eq.row(np.zeros(ne));eq.add(row+u,cols,1);eq.add(row+np.arange(ne),C.ids[p],-1)
        row=eq.row(np.zeros(nr));eq.add(row+v,cols,1);eq.add(row+np.arange(nr),C.ids[o],-1)
        for t in (1,-1):
            row=ine.row(np.zeros(ne));ine.add(row+u,cols,-np.sqrt(2+2*t*r[v]))
            for z in [k,l]:
                f,a,b,c=C.face(i,j,z);X=C.faceatom[f];ids=C.ids[C.n+f];Y=frame(X,a,b,c,1)
                ine.add(row+C.xyz[:,c],ids,Y[:,0 if t==1 else 2])
    aux=offset-len(obj)
    G=sp.vstack([sp.hstack([G,sp.csc_matrix((len(H),aux))]),eq.make(offset),ine.make(offset),sp.hstack([sp.csc_matrix((aux,len(obj))),-sp.eye(aux)])],format='csc')
    H=np.r_[H,eq.rhs,ine.rhs,np.zeros(aux)]
    return G,H,cones+[cl.ZeroConeT(len(eq.rhs)),cl.NonnegativeConeT(len(ine.rhs)+aux)],np.r_[obj,np.zeros(aux)]
