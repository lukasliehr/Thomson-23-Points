from cutfit import *
def rounded(path,out,slack):
    d=json.loads(Path(path).read_text())
    T=Train(d['degrees'],[next(graph('small'))]) if d['degrees']==[4,5,6] or d['degrees']==[0] else Train(d['degrees'],[list(graph('min5'))[600]])
    x=np.r_[d['lam'],np.ravel(d['H']),np.ravel(d['B'])]
    x=np.rint(x*sc)/sc
    # Dense sampling in l,x,y and polishing each local minimum.
    lo=np.arcsin(np.sqrt((1-.808)/(2*(1-.81**2))))
    bounds=[(lo,np.pi/3),(0,1),(0,1)]
    def tt(y):
        a,b,c=np.array(y).reshape(-1,3).T
        u=a+(np.pi-3*a)*b;v=a+(np.pi-3*a)*(1-b)*c
        w=np.pi-u-v
        return 1-((1-.808)/np.sin(a)**2)[:,None]*np.sin(np.stack([u,v,w],axis=1))**2
    from scipy.ndimage import minimum_filter
    pts=np.stack(np.meshgrid(*[np.linspace(a,b,24) for a,b in bounds])).reshape(3,-1).T
    t=tt(pts)
    floors=[]
    for i,fr in enumerate(T.frames):
        def fun(y):
            return float((T.matrix(tt(y),fr)@x)[0])
        v=(T.matrix(t,fr)@x).reshape(24,24,24)
        idx=np.where((minimum_filter(v,3)==v).ravel())[0]
        vals=[minimize(fun,y,method='L-BFGS-B',bounds=bounds,options={'ftol':1e-14}).fun for y in pts[idx[np.argsort(v.ravel()[idx])[:30]]]]
        floors.append(min(vals)-slack)
        print(T.classes[i],d['floors'][i],floors[-1])
    d['floors']=floors
    d['shape']='trunc'
    for k in ['B','H','lam','floors']:d[k]=np.rint(np.array(d[k])*sc).astype('int64').tolist()
    Path(out).write_text(json.dumps(d,separators=(',',':'))+'\n')
if __name__=='__main__':rounded(sys.argv[1],sys.argv[2],float(sys.argv[3]))
