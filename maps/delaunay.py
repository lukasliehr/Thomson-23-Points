"""Numerical Delaunay trial only. The altitude cut does not impose the full Delaunay condition."""
from fans import *
def sample(ne,nn,ell,altitude,max_nonedge):
    params=(2*altitude**2-1,max_nonedge,.816,max_nonedge,max_nonedge)
    A=dict(graphs())[744]
    start=time.monotonic()
    obj,G,rhs,cones=setup(A,params,ne,nn,ell,1,altitude=altitude)
    cfg=cl.DefaultSettings()
    cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-7;cfg.tol_gap_rel=1.e-9;cfg.tol_feas=1.e-9
    res=cl.DefaultSolver(sp.csc_matrix((len(obj),len(obj))),obj,G,rhs,cones,cfg).solve()
    print('Delaunay pilot',ne,nn,ell,params,altitude,G.shape,res.status,res.iterations,'margin',round(float(res.obj_val-U),9),'secs',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':
    for c in [.81,.84,.85]:
        sample(16,65,6,c,.547)
