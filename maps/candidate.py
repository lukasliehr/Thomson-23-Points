"""Numerical angular model on the candidate. Include the trial atom in each marginal."""
from fans import *
from census import trial
def candidate(ne,nn,ell,penalty,fan=1,params=(.53,.53,.816,.53,.53)):

    A=dict(graphs())[600];p=matching(trial(),A)[0]
    X=np.loadtxt('points.txt')
    X=X/np.linalg.norm(X,axis=1)[:,None]
    Y=np.empty_like(X);Y[list(p)]=X
    star=Y@Y.T
    start=time.monotonic()
    obj,G,rhs,cones=setup(A,params,ne,nn,ell,fan,star,penalty)
    cfg=cl.DefaultSettings()
    cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1.e-7;cfg.tol_gap_rel=1.e-9;cfg.tol_feas=1.e-9
    res=cl.DefaultSolver(sp.csc_matrix((len(obj),len(obj))),obj,G,rhs,cones,cfg).solve()
    print('candidate',params,ne,nn,ell,'penalty',penalty,'fans',fan,G.shape,res.status,res.iterations,'margin',round(float(res.obj_val-U),9),'secs',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':
    ne,nn=map(int,sys.argv[1:3])
    for ell,pen,fan in [(6,0,0),(6,0,1),(8,0,1),(8,.01,1),(8,.001,1)]:
        candidate(ne,nn,ell,pen,fan)
