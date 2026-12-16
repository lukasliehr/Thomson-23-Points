"""Local scalar covariance lift to impose exact closure of angles in a cyclic link."""
from solver import *
def local(C,G,H,cones,obj,mode):
    eq=Lin();PSD=Lin();offset=len(obj);sizes=[]
    for group in C.verts:
        i=group[0][0];nbr=set(np.where(C.A[i])[0].tolist())
        cyc=[min(nbr)]
        while set(cyc)!=nbr:
            cyc.append(min((nbr-set(cyc))&set(np.where(C.A[cyc[-1]])[0].tolist())))
        d=len(cyc);sym=mode
        # angle deviations first, then feature(s) of each spoke.
        n=1+d*(sym+1)
        def A(j):return 1+j%d
        def Z(j):return [1+d+(j%d)*sym+s for s in range(sym)]
        def features(x):
            t=(x-.67)/.17
            return [t,(t<-.82).astype(float),t*t][:sym]
        row=PSD.row(np.zeros(n*(n+1)//2));sizes.append(n);PSD.rhs[row]=1
        def loc(a,b):
            return min(a,b)+max(a,b)*(max(a,b)+1)//2
        known=set([(0,0)])
        def add(a,b,ids,v):
            if (min(a,b),max(a,b)) in known:return
            known.add((min(a,b),max(a,b)))
            PSD.add(row+loc(a,b),ids,v*(1. if a==b else np.sqrt(2)))
        for j in range(d):
            f,a,b,c=C.face(i,cyc[j],cyc[(j+1)%d]);X=C.faceatom[f];ids=C.ids[C.n+f]
            u,v,w=X[:,a],X[:,b],X[:,c]
            alpha=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
            Y=[1.,(alpha-2*np.pi/d)/.35]+features(w)+features(v)
            ix=[0,A(j)]+Z(j)+Z(j+1)
            for x,r in enumerate(ix):
                for y,s in enumerate(ix[:x+1]):add(r,s,ids,Y[x]*Y[y])
        J=np.tril_indices(n)
        for j,k in zip(*J):
            if (k,j) in known:continue
            PSD.add(row+loc(k,j),offset,np.sqrt(2.));offset+=1
        for j in range(1,n):
            r=eq.row([0.])
            for k in range(d):
                h=A(k);p=row+loc(h,j)
                eq.add(r,p,1. if h==j else 1./np.sqrt(2.))
    B=PSD.make(offset);F=eq.make(B.shape[0])
    G=sp.vstack([sp.hstack([G,sp.csc_matrix((len(H),offset-len(obj)))]),F@B,-B],format='csc')
    H=np.r_[H,eq.rhs,PSD.rhs]
    return G,H,cones+[cl.ZeroConeT(len(eq.rhs))]+[cl.PSDTriangleConeT(m) for m in sizes],np.r_[obj,np.zeros(offset-len(obj))]
