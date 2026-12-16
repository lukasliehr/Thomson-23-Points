"""Numerical comparison only. Face distributions agree on the three edge marginals and close angular sums."""
from marginals import *
from itertools import combinations
def setup(A,params,ne,nn,ell,fan,star=None,penalty=0,altitude=None):
    orbits,B,blocks=orbit_data(A)
    m=A@A
    perms=matching(A,A)
    k=len(orbits); types=table_types(*params)
    point=[];atoms=[];weight=[]; pid={};off={}; edge=None
    for p,o in enumerate(orbits):
        i,j=o[0];lo,hi=types[5 if A[i,j] else min(m[i,j],4)]
        t=np.linspace(float(lo),float(hi),ne if A[i,j] else nn)
        if star is not None:
            assert max(abs(star[i,j]-star[r,s]) for r,s in o)<1e-11
            assert float(lo)-1e-12<=star[i,j]<=float(hi)+1e-12
            t[1+np.argmin(abs(t[1:-1]-star[i,j]))]=star[i,j]
            t.sort()
        if A[i,j]:edge=t
        for s in o:pid[s]=p
        off[p]=len(point)
        point+=t.tolist();atoms.extend([p]*len(t));weight.extend([len(o)]*len(t))
    n=len(point)
    point=np.array(point);atoms=np.array(atoms)
    agg=sp.coo_matrix((np.ones(n),(atoms,np.arange(n))),shape=(k,n)).tocsc()
    obj=np.array(weight)/np.sqrt(2-2*point)
    if star is not None:
        centers=np.array([star[o[0]] for o in orbits])[atoms]
        obj-=penalty*np.array(weight)*(point-centers)**2
    P=legvander(point,ell).T
    # Face and vertex orbits
    def orbitize(X):
        X=set(X);Y=[]
        while X:
            x=min(X); y=sorted({tuple(sorted(p[i] for i in x)) for p in perms})
            X.difference_update(y);Y.append(y)
        return Y
    faces=orbitize((i,j,h) for i,j,h in combinations(range(N),3) if A[i,j] and A[i,h] and A[j,h])
    verts=orbitize((i,) for i in range(N))
    vid={i:v for v,group in enumerate(verts) for i, in group}
    assert sum(map(len,faces))==42
    if fan:
        xyz=np.indices((ne,ne,ne)).reshape(3,-1).T
        if altitude is not None:
            assert star is None
            u,v,w=edge[xyz].T
            det=1+2*u*v*w-u*u-v*v-w*w
            co=3-u*u-v*v-w*w+2*(u*v+u*w+v*w-u-v-w)
            xyz=xyz[(det>0)&(det>=altitude**2*co-1.e-12)]
        abc=edge[xyz]
        u,v,w=[np.roll(abc,z,axis=1) for z in range(3)]
        ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
        assert np.isfinite(ang).all()
        nt=len(xyz);nv=len(verts)
        nc=n+nt*len(faces); h=3*ne*len(faces)+nv
        r=[];c=[];data=[];s=0
        for f,group in enumerate(faces):
            tri=group[0];ids=n+f*nt+np.arange(nt)
            if star is not None:
                abc=np.stack([point[off[pid[tuple(j for j in tri if j!=i)]]+xyz[:,a]] for a,i in enumerate(tri)],axis=1)
                u,v,w=[np.roll(abc,z,axis=1) for z in range(3)]
                ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
                assert np.isfinite(ang).all()
            for a,i in enumerate(tri):
                p=pid[tuple(j for j in tri if j!=i)]
                r.extend((s+xyz[:,a]).tolist());c.extend(ids.tolist());data.extend([1]*nt)
                r.extend((s+np.arange(ne)).tolist());c.extend((off[p]+np.arange(ne)).tolist());data.extend([-1]*ne)
                r.extend([h-nv+vid[i]]*nt);c.extend(ids.tolist());data.extend((len(group)*ang[:,a]).tolist())
                s+=ne
        M=sp.coo_matrix((data,(r,c)),shape=(h,nc)).tocsc()
        rhs=np.r_[np.zeros(h-nv),2*np.pi*np.array(list(map(len,verts)))]
    else:
        nc=n;h=0;M=sp.csc_matrix((h,n));rhs=np.array([])
    pad=lambda H:sp.hstack((H,sp.csc_matrix((H.shape[0],nc-n))),format='csc')
    cons=[pad(agg),M,-sp.eye(nc,format='csc')];rhs=[np.ones(k),rhs,np.zeros(nc)]
    cones=[cl.ZeroConeT(k+h),cl.NonnegativeConeT(nc)]
    for l in range(1,ell+1):
        F=agg@sp.diags(P[l])
        for z,R,diag in blocks:
            cons.append(pad(-sp.csc_matrix(R)@F));rhs.append(diag)
            cones.append(cl.PSDTriangleConeT(z))
    return np.r_[obj,np.zeros(nc-n)],sp.vstack(cons,format='csc'),np.concatenate(rhs),cones
def testfan(key,ne,nn,ell,fan,idx=744):
    params={'middle':(.49,.49,.82,.1,.35),'tight':(.55,.44,.79,-.1,.3),'union':(.53,.49,.816,.1,.35),'broad':(.53,.53,.816,.53,.53)}[key]
    A=dict(graphs())[idx]
    start=time.monotonic()
    obj,G,rhs,cones=setup(A,params,ne,nn,ell,fan)
    cfg=cl.DefaultSettings()
    cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-7;cfg.tol_gap_rel=1.e-9;cfg.tol_feas=1.e-9
    res=cl.DefaultSolver(sp.csc_matrix((len(obj),len(obj))),obj,G,rhs,cones,cfg).solve()
    print('sample',idx,key,ne,nn,ell,fan,G.shape,res.status,res.iterations,'margin',round(float(res.obj_val-U),8),'secs',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':
    for key in ['tight','broad']:
        for fan in [0,1]:
            testfan(key,10,30,6,fan)
