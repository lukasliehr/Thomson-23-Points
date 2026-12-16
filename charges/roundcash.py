"""Numerical proposal and floor polishing. Only pressure.py accepts inequalities."""
from enhanced import *
def rounded(name,path,slack):
    d=np.load(name+'.npz')
    bank=Wider(tuple(d['degrees'].tolist()),int(d['K']),int(d['mode']))
    sc=10**12
    x=np.rint(d['x']*sc)/sc
    lo=np.arcsin(np.sqrt((1-.808)/(2*(1-.81**2))))
    bounds=[(lo,np.pi/3),(0,1),(0,1)]
    def tt(y):
        a,b,c=np.array(y).reshape(-1,3).T
        u=a+(np.pi-3*a)*b;v=a+(np.pi-3*a)*(1-b)*c
        w=np.pi-u-v
        return 1-((1-.808)/np.sin(a)**2)[:,None]*np.sin(np.stack([u,v,w],axis=1))**2
    from scipy.ndimage import minimum_filter
    from scipy.optimize import minimize
    n=27
    pts=np.stack(np.meshgrid(*[np.linspace(a,b,n) for a,b in bounds])).reshape(3,-1).T
    t=tt(pts)
    vals=bank.losses(x,bank.features(t))
    floors=[]
    for i,fr in enumerate(bank.frames):
        def fun(y):
            return float((bank.matrix(bank.features(tt(y)),i,np.array([0]))@x)[0])
        v=vals[i].reshape(n,n,n)
        idx=np.where((minimum_filter(v,3)==v).ravel())[0]
        opt=[minimize(fun,y,method='L-BFGS-B',bounds=bounds,options={'ftol':1e-14}).fun for y in pts[idx[np.argsort(v.ravel()[idx])[:55]]]]
        floors.append(min(opt)-slack)
        print(bank.faces[i],d['floor'][i],floors[-1],flush=True)
    l,h,b=bank.coords(x)
    out=dict(degrees=bank.degrees,K=bank.K,mode=bank.mode,lam=l,H=h,B=b,floors=floors)
    for k in ['B','H','lam','floors']:out[k]=np.rint(np.array(out[k])*sc).astype('int64').tolist()
    Path(path).write_text(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':rounded(sys.argv[1],sys.argv[2],float(sys.argv[3]))
