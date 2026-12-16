"""Each root projects its neighbors to a scalar covariance and a tangent Gram."""
from solver import *
def polar(C,G,H,cones,obj,mode):
    PSD=Lin();offset=len(obj);sizes=[];S=mode%10
    for group in C.verts:
        i=group[0][0];nbr=set(np.where(C.A[i])[0].tolist())
        if S==2:nbr|=set(np.where((C.A@C.A)[i])[0].tolist())-{i}
        if S==3:nbr=set(range(N))-{i}
        nbr=sorted(nbr);d=len(nbr)
        n=d+1;row=PSD.row(np.zeros(n*(n+1)//2));sizes.append(n);PSD.rhs[row]=1
        row2=PSD.row(np.zeros(d*(d+1)//2));sizes.append(d)
        def loc(a,b):return min(a,b)+max(a,b)*(max(a,b)+1)//2
        for j,r in enumerate(nbr):
            p=C.pid[edge(i,r)];ids=C.ids[p];t=C.atom[p]
            PSD.add(row+loc(0,j+1),ids,np.sqrt(2)*t)
            PSD.add(row+loc(j+1,j+1),ids,t*t)
            PSD.add(row2+loc(j,j),ids,1-t*t)
            for k,s in enumerate(nbr[:j]):
                rr=row+loc(j+1,k+1);ss=row2+loc(j,k)
                p=C.pid[edge(r,s)]
                PSD.add(ss,C.ids[p],np.sqrt(2)*C.atom[p])
                if key(i,r,s) in C.fid:
                    f,a,b,c=C.face(i,r,s);X=C.faceatom[f];ids=C.ids[C.n+f];v=np.sqrt(2)*X[:,b]*X[:,c]
                    PSD.add(rr,ids,v);PSD.add(ss,ids,-v)
                else:
                    PSD.add(rr,offset,1);PSD.add(ss,offset,-1);offset+=1
    B=PSD.make(offset)
    G=sp.vstack([sp.hstack([G,sp.csc_matrix((len(H),offset-len(obj)))]),-B],format='csc')
    H=np.r_[H,PSD.rhs]
    return G,H,cones+[cl.PSDTriangleConeT(m) for m in sizes],np.r_[obj,np.zeros(offset-len(obj))]
