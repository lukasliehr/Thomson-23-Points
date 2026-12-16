"""Numerical targets for exact fan checks. None of these minima are assumed true."""
from angle_search import *
from scipy.optimize import minimize
def targets(name):
    d=json.loads(Path(name+'.json').read_text())
    Z=np.array(d['Z'],float)/1e12;beta=np.array(d['beta'],float)/1e12;lam=np.array(d['lam'])/1e12
    A=dict(graphs())[744];m=A@A
    types=table_types(*d['params']); pid={tuple(pair):p for p,o in enumerate(d['orbits']) for pair in o}
    vid={i:v for v,o in enumerate(d['verts']) for i, in o}
    q=np.zeros((len(d['orbits']),beta.shape[-1]))
    cost=-np.trace(Z,axis1=1,axis2=2).sum()-2*np.pi*sum(len(o)*l for l,o in zip(lam,d['verts']))
    faces=[];pairs=[]
    for f,group in enumerate(d['faces']):
        tri=group[0]; L=len(group)*lam[[vid[i] for i in tri]]
        for k,i in enumerate(tri): q[pid[tuple(j for j in tri if j!=i)]]+=beta[f,k]
        def fun(X):
            x=.673+.143*X
            u,v,w=[np.roll(x,z,axis=-1) for z in range(3)]
            ang=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
            return ang@L+sum(poly.polyval(X[...,k],beta[f,k]) for k in range(3))
        X=np.array(np.meshgrid(*([np.linspace(-1,1,16)]*3))).reshape(3,-1).T
        Y=fun(X); z=np.min(Y)
        for i in np.r_[np.argsort(Y)[:8],[0,len(Y)-1]]:
            res=minimize(fun,X[i],bounds=[(-1.,1.)]*3,method='L-BFGS-B',options={'ftol':1e-14,'gtol':1e-11})
            z=min(z,res.fun)
        faces.append(z)
    for p,o in enumerate(d['orbits']):
        i,j=o[0];lo,hi=types[5 if A[i,j] else min(m[i,j],4)]
        u=np.linspace(float(lo),float(hi),7001)
        coeff=sum(Z[:,i,j] for i,j in o)
        Y=len(o)/np.sqrt(2-2*u)-2*legvander(u,6)[:,1:]@coeff-poly.polyval((u-.673)/.143,q[p])
        pairs.append(np.min(Y))
    print(name,'cost',cost,'pairs',sum(pairs),'faces',sum(faces),'margin',cost+sum(pairs)+sum(faces)-203.930190663,flush=True)
    d['floors']=[int(np.floor(v*1e8)) for v in pairs+faces]
    Path(name+'t.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
if __name__=='__main__':
    for name in sys.argv[1:]:targets(name)
