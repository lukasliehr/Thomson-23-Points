"""Numerical targets for full-hull subcells in graph 744. The lower edge cutoff can be below .53."""
from solver import *
from scipy.optimize import minimize
import numpy.polynomial.polynomial as poly
def minimize_all(C,lo,hi=.808,path=None,override=None):
    if override is not None:d=override
    else:d=json.loads((old/'fa22t.json').read_text())
    Z=np.array(d['Z'],float)/1e12;beta=np.array(d['beta'],float)/1e12;lam=np.array(d['lam'])/1e12
    M=C.A@C.A
    q=np.zeros((len(C.pairs),beta.shape[-1]))
    cost=-np.trace(Z,axis1=1,axis2=2).sum()-2*np.pi*sum(len(o)*l for l,o in zip(lam,C.verts))
    faces=[];pairs=[]
    for f,group in enumerate(C.faces):
        tri0=group[0];L=len(group)*lam[[C.vid[i] for i in tri0]]
        for k,i in enumerate(tri0): q[C.pid[tuple(j for j in tri0 if j!=i)]]+=beta[f,k]
        def fun(X):
            x=.673+.143*X
            u,v,w=[np.roll(x,z,axis=-1) for z in range(3)]
            ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
            return ang@L+sum(poly.polyval(X[...,k],beta[f,k]) for k in range(3))
        x0=(lo-.673)/.143;x1=(hi-.673)/.143
        X=np.array(np.meshgrid(*([np.linspace(x0,x1,18)]*3))).reshape(3,-1).T
        Y=fun(X); z=np.min(Y)
        for i in np.r_[np.argsort(Y)[:6],[0,len(Y)-1]]:
            res=minimize(fun,X[i],bounds=[(x0,x1)]*3,method='L-BFGS-B',options={'ftol':1e-14,'gtol':1e-11})
            z=min(z,res.fun)
        faces.append(z)
    for p,o in enumerate(C.pairs):
        i,j=o[0];m=M[i,j]
        l,r=(lo,hi) if C.A[i,j] else ((2*m*lo*lo/(1+(m-1)*hi)-1 if m else -1),[.338,.515,.53][m])
        u=np.linspace(float(l),float(r),9001)
        coeff=sum(Z[:,i,j] for i,j in o)
        Y=len(o)/np.sqrt(2-2*u)-2*legvander(u,6)[:,1:]@coeff-poly.polyval((u-.673)/.143,q[p])
        pairs.append(np.min(Y))
    print(C.idx,'lo',lo,'cost',cost,'pairs',sum(pairs),'faces',sum(faces),'margin',cost+sum(pairs)+sum(faces)-203.930190663,flush=True)
    d['floors']=[int(np.floor(v*1e8)) for v in pairs+faces]
    d['lo']=str(lo)
    if path:Path(path+'.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
    return d
if __name__=='__main__':
    C=Chart(744)
    for lo in [.53,.525,.52,.515,.51,.5,.49,.48]:minimize_all(C,lo,path='b'+str(round(lo*1000)))
