from chamber import *
def minimize(f,lo,hi):
    s=.5*(lo+hi);rr=.5*(hi-lo)
    seeds=np.array(list(itertools.product([-1.,0.,1.],repeat=5)))
    D=seeds.copy()
    S=(D==0).astype(float)
    def fun(Y):return f(s+rr*Y)
    for it in range(5):
        h=.0005;K=np.eye(5)*h
        q=np.vstack((np.zeros((1,5)),K,-K,[K[i]+K[j] for i,j in choose(range(5),2)]))
        t=fun((D+q[:,None,:]).reshape(-1,5)).reshape(len(q),-1)
        g=(t[1:6]-t[6:11]).T/(2*h)
        H=np.zeros((len(D),5,5));ii=np.arange(5)
        H[:,ii,ii]=(t[1:6]+t[6:11]-2*t[0]).T/h**2
        for a,(i,j) in enumerate(choose(range(5),2)):H[:,i,j]=H[:,j,i]=(t[11+a]-t[i+1]-t[j+1]+t[0])/h**2
        H*=S[:,:,None]*S[:,None,:];H[:,ii,ii]+=1-S
        H[:,ii,ii]+=np.maximum(0,1e-5-np.linalg.eigvalsh(H)[:,[0]])
        dir=np.linalg.solve(H,(S*g)[:,:,None])[:,:,0]
        cand=np.clip(D[None,:,:]-np.array([0.,.25,.5,1.])[:,None,None]*dir,-1.,1.)
        val=fun(cand.reshape(-1,5)).reshape(len(cand),-1)
        D=cand[val.argmin(0),np.arange(len(D))]
    V=fun(D)
    return V.min(),s+rr*D[V.argmin()]
