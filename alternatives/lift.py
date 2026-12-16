"""Joint Gram lift of all point vectors and all oriented edge cross products."""
from solver import *
def signed(i,j,k):
    return 1-2*((int(i>j)+int(i>k)+int(j>k))%2)
def lift(C,G,H,cones,obj,mode):
    data=C.data
    signs={key(*t):signed(*t) for t in data['chart']['faces']}
    edges=[tuple(map(int,e)) for e in zip(*np.where(np.triu(C.A,1)))]
    n=N+len(edges);M=[]
    for p in C.perms:
        g=np.zeros((n,n));g[:N,:N]=np.eye(N)[np.array(p)]
        i,j,k=data['chart']['faces'][0]
        s=signs[key(p[i],p[j],p[k])]*signed(p[i],p[j],p[k])
        for z,(i,j) in enumerate(edges):
            g[N+z,N+edges.index(edge(p[i],p[j]))]=s*(1 if p[i]<p[j] else -1)
        M.append(g)
    Vs=projectors(C.perms,M)
    nb=len(Vs);sizes=[v.shape[1] for v in Vs]
    # Explicit moment coefficients of the full 86x86 Gram.
    # Known moments are attached via auxiliary equalities to keep the cone sparse.
    blocks=[];dims=0
    for v in Vs:
        m=v.shape[1]; jj,ii=np.tril_indices(m)
        R=np.einsum('ip,jp->pij',v[:,ii],v[:,jj]).reshape(len(ii),n*n)
        R*=np.where(jj==ii,1.,np.sqrt(2.))[:,None]
        R[abs(R)<1e-10]=0;blocks.append(sp.csc_matrix(R));dims+=len(ii)
    R=sp.vstack(blocks,format='csc')
    vals=Lin();L=Lin();unknown={};known={}
    def atom(tag,ids=None,X=None):
        target=known if ids is not None else unknown
        if tag in target:return target[tag]
        h=len(unknown)+len(known);target[tag]=h
        if ids is not None:
            vals.row([0]);vals.add(len(known)-1,ids,X)
        return h
    def add(i,j,c,s=1.):
        L.add(i*n+j,c,s)
        if i!=j:L.add(j*n+i,c,s)
    for i in range(N):
        for j in range(i):
            p=C.pid[j,i]
            add(i,j,atom(('e',p),C.ids[p],C.atom[p]))
    for z,(i,j) in enumerate(edges):
        w=z+N;p=C.pid[i,j]
        add(w,w,atom(('n',p),C.ids[p],1-C.atom[p]**2))
        for k in range(N):
            if k in (i,j):continue
            t=key(i,j,k)
            if t in signs:
                f=C.fid[t];x,y,z0=C.faceatom[f].T;D=np.sqrt(1-x*x-y*y-z0*z0+2*x*y*z0)
                add(k,w,atom(('d',f),C.ids[C.n+f],D),signs[t]*signed(i,j,k))
            else:
                add(k,w,atom(('unk',t) if mode!=2 else ('unk',w,k)),signed(i,j,k))
        for z1,(a,b) in enumerate(edges[:z]):
            v=z1+N;common=set([i,j])&set([a,b])
            if common:
                c=common.pop();q=i+j-c;r=a+b-c
                if C.A[q,r]:
                    f,ci,qi,ri=C.face(c,q,r);t=C.faceatom[f]
                    add(w,v,atom(('yy',f,ci),C.ids[C.n+f],t[:,ci]-t[:,qi]*t[:,ri]),1 if (i==c)==(a==c) else -1)
                    continue
            add(w,v,atom(('free',w,v)))
    L.row([0]*(n*n))
    m=len(known)+len(unknown)
    A=R@L.make(m)
    # Free columns that are exactly equal up to sign can be dropped, others are orthogonal orbit representatives.
    A=A.tocsc();A.data[np.abs(A.data)<1e-10]=0;A.eliminate_zeros()
    kept=list(known.values());seen=set()
    for j in unknown.values():
        u,v=A.indptr[j:j+2]
        if v==u:continue
        fingerprint=(tuple(A.indices[u:v]),tuple(np.rint(A.data[u:v]/A.data[u]*1e8)))
        if fingerprint not in seen:kept.append(j);seen.add(fingerprint)
    A=A[:,kept]
    B=vals.make(C.N);q=len(kept)
    G=sp.vstack([sp.hstack([G,sp.csc_matrix((len(H),q))]),
      sp.hstack([B,-sp.eye(len(known),q)]),sp.hstack([sp.csc_matrix((dims,C.N)),-A])],format='csc')
    H=np.r_[H,np.zeros(len(known)),R@np.diag(np.r_[np.ones(N),np.zeros(len(edges))]).flatten()]
    cones=cones+[cl.ZeroConeT(len(known))]+[cl.PSDTriangleConeT(m) for m in sizes]
    print('lift',q,len(known),dims,sizes,flush=True)
    return G,H,cones,np.r_[obj,np.zeros(q)]
