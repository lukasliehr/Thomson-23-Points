from fast import *
from scanner import Scanner as Quick
from native import refine
from tree import save
def option(X,c,w):
    raw,goal,M,vv,cost=c.scan(w,20)
    n=20
    u=np.zeros((63,n))
    for k in range(3):np.add.at(u,c.s.D[:,k],vv.reshape(42,n,n,n).min(tuple(z+1 for z in range(3) if z!=k)))
    u-=u.min(1,keepdims=True)
    t=np.linspace(*X.T,n).T
    a=np.minimum.accumulate(u,axis=1)
    b=np.minimum.accumulate(u[:,::-1],axis=1)[:,::-1]
    sc=u-4*np.maximum(np.roll(a,1,1),np.roll(b,-1,1))
    sc[(t-X[:,0,None]<24)|(X[:,1,None]-t<24)]=-1e8
    sc[:,:2]=-1e8;sc[:,-2:]=-1e8
    E=np.where((orbit<=38)&(X[:,1]>710)&(X[:,0]<610))[0]
    if len(E):
       sc[E]+=(.00023*(orbit[E]==38)+100)[:,None]
    else:
       sc-=.00004*np.abs(t-center[:,None]*1024)
    e,k=np.unravel_index(sc.argmax(),sc.shape)
    m=int(round(t[e,k]))
    if not X[e,0]<m<X[e,1]:
        e=int(np.diff(X,axis=1).argmax());m=int(X[e].sum()//2)
    assert X[e,0]<m<X[e,1]
    return int(e),m
def worker(args):
    path,t,X,prev=args;started=time.process_time()
    c=Quick(X);p=path/f'n{t}'
    tag=path/f'n{t[:-1]}.npy' if t else path/'init.npy'
    x=np.load(tag)
    prior=tag.with_suffix('.center')
    target=np.fromfile(prior,'<f8') if prior.exists() else home
    modify(x,target,hold=False)
    y=frozen(c,x,3,.69)
    raw,_,_,_,_=c.scan(y,24)
    ok,v=0,np.zeros(5)
    best=y;r0=raw;z='f';savec=target
    if raw>.0014:
        raw,w,q,(ok,v)=classify(c,y,False,30);r0=raw
    if ok!=1 and raw>-.0023:
       z='r'
       y=refine(c,y,4)
       raw,w,q,(ok,v)=classify(c,y,False,35);r0=raw;best=y
    if ok!=1 and (r0>-.00016 and z=='r' or len(t)>=17 and r0>-.0014 and len(t)%3==0 or len(t)%7==0 and r0>-.004):
       z='m'
       if len(t)>=15 and not prior.exists():
            guide,en=constrained(X)
            target=home*.33+guide*.67
            savec=target;y=modify(y,target)
       y=refine(c,y,5 if r0>-.00065 else 4)
       raw,w,q,(ok,v)=classify(c,y,False,39);r0=raw;best=y
    if ok==1:
       save(p.with_suffix('.bin'),np.r_[w,q].astype('<i4').tobytes());action=None
    else:
       e,m=option(X,c,best)
       action=[e,m]
       np.save(p.with_suffix('.npy'),best)
       if prior.exists() or savec is not home:save(p.with_suffix('.center'),savec.astype('<f8').tobytes())
    row=[action,float(r0),float(v[0]),time.process_time()-started,z]
    save(p.with_suffix('.json'),json.dumps(row[:4]).encode());return row[:4]
if __name__=="__main__":
    mtree.worker=worker
    a,b,l=map(int,sys.argv[1:4]);transition(a,b,l,sys.argv[4],sys.argv[5],int(sys.argv[6]))
