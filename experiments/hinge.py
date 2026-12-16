"""Finite samples of face constraints on a prescribed hull triangulation.
Not a continuum certificate. Works on graph 744 or the candidate.
Each incidence is averaged over its entire orbit."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'maps'))
import os
os.chdir(Path(__file__).resolve().parents[1]/'maps')
from fans import *
def sample(idx,ne,nn,mode,ell=6):
    start=time.monotonic()
    A=dict(graphs())[idx]
    perms=matching(A,A)
    orbs,_,blocks=orbit_data(A)
    m=A@A
    params=(.3122,.53,.808,.338,.515)
    types=table_types(*params)
    obj,G,rhs,cones=setup(A,params,ne,nn,ell,1,altitude=.81)
    edge=np.linspace(.3122,.808,ne)
    xyz=np.indices((ne,ne,ne)).reshape(3,-1).T
    u,v,w=edge[xyz].T
    det=1+2*u*v*w-u*u-v*v-w*w
    co=3-u*u-v*v-w*w+2*(u*v+u*w+v*w-u-v-w)
    xyz=xyz[(det>0)&(det>=.81**2*co-1.e-12)]
    abc=edge[xyz];nt=len(xyz)
    def orbitize(X):
        X=set(X);Y=[]
        while X:
            x=min(X); y=sorted({tuple(sorted(p[i] for i in x)) for p in perms})
            X.difference_update(y);Y.append(y)
        return Y
    faces=orbitize((i,j,h) for i,j,h in combinations(range(N),3) if A[i,j] and A[i,h] and A[j,h])
    oids={e:p for p,o in enumerate(orbs) for e in o}
    def orbit(i,j):return oids[tuple(sorted((i,j)))]
    cum=np.cumsum([0]+[ne if A[o[0]] else nn for o in orbs])
    assert len(obj)==cum[-1]+len(faces)*nt
    rows=[];cols=[];vals=[];ri=0;h=[]
    def add(row,col,val):
        x,y,a=np.broadcast_arrays(row,col,val)
        rows.extend(x.tolist());cols.extend(y.tolist());vals.extend(a.tolist())
    for p,o in enumerate(orbs):
        i,j=o[0]
        if A[i,j]:add(0,np.arange(cum[p],cum[p+1]),len(o)*(edge<.53))
    h.append(13);ri=1
    levels=[.001,.05,.1,.18,.27,.39,.56,.8]
    for p,o in enumerate(orbs):
        i,j=o[0]
        if not A[i,j]:continue
        k,l=np.flatnonzero(A[i]*A[j]);opp=orbit(k,l);count=m[k,l]
        lo,hi=types[min(count,4)]
        tt=np.linspace(float(lo),float(hi),nn)
        # - sum D_e <= 0 per atom. Contribution from each face is weighted by its orbit size.
        for f,group in enumerate(faces):
            tri=group[0];ids=cum[-1]+f*nt+np.arange(nt)
            for a,r in enumerate(tri):
                if p!=orbit(*[s for s in tri if s!=r]):continue
                t,u,v=np.roll(abc,-a,axis=1).T
                D=np.sqrt(1-t*t-u*u-v*v+2*t*u*v)
                fac=len(group)/len(o)
                if mode>=1:add(ri+xyz[:,a],ids,-fac*(1+t-u-v)/D)
                if mode>=3:
                    D0=(1+t-u-v)/D
                    for a0,y in enumerate(levels):
                        z0=np.where(D0 < -y,1.,np.where(D0>=y,-1.,0.))
                        active=(z0!=0)&(t<.655)
                        add(ri+ne*(1+a0)+xyz[active,a],ids[active],fac*z0[active])
                if mode==2:
                    # separable upper or lower constraints on the product across the diagonal
                    b=(u+v)/np.sqrt(2+2*t)
                    z=D/np.sqrt(1-t*t)
                    for s,c0 in enumerate([.51,.60,.69,.78,.87]):
                        add(ri+ne+s,ids,fac*2*c0*b)
                        add(ri+ne+5+s,ids,fac*2*c0*z)
        if mode>=1:
            ri+=ne;h.extend(np.zeros(ne))
        if mode>=3:
            h.extend(np.zeros(len(levels)*ne));ri+=len(levels)*ne
        if mode==2:
            for s,c0 in enumerate([.51,.60,.69,.78,.87]):
                add(ri+s,np.arange(cum[opp],cum[opp+1]),-tt)
                add(ri+5+s,np.arange(cum[opp],cum[opp+1]),tt)
            h.extend([1+2*c0*c0 for c0 in [.51,.60,.69,.78,.87]]*2);ri+=10
    extra=sp.coo_matrix((vals,(rows,cols)),shape=(ri,len(obj))).tocsc()
    G=sp.vstack([G,extra],format='csc');rhs=np.r_[rhs,h];cones.append(cl.NonnegativeConeT(ri))
    cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-7;cfg.tol_gap_rel=1.e-9;cfg.tol_feas=1.e-9
    res=cl.DefaultSolver(sp.csc_matrix((len(obj),len(obj))),obj,G,rhs,cones,cfg).solve()
    print('pilot',idx,ne,nn,ell,mode,G.shape,res.status,res.iterations,'margin',round(float(res.obj_val-U),9),'secs',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':sample(*map(int,sys.argv[1:]))
