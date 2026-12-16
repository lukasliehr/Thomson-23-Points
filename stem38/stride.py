"""Numerical proposal with one pass through the weak edges and adaptive angular centers."""
from translate import *
from tree import save
def option(X,c,w):
    n=21
    raw,goal,M,vv,cost=c.scan(w,n)
    u=np.zeros((63,n))
    for k in range(3):np.add.at(u,c.s.D[:,k],vv.reshape(42,n,n,n).min(tuple(z+1 for z in range(3) if z!=k)))
    u-=u.min(1,keepdims=True)
    t=np.linspace(*X.T,n).T
    a=np.minimum.accumulate(u,axis=1)
    b=np.minimum.accumulate(u[:,::-1],axis=1)[:,::-1]
    sc=u-4*np.maximum(np.roll(a,1,1),np.roll(b,-1,1))
    sc[(t-X[:,0,None]<24)|(X[:,1,None]-t<24)]=-1e8
    sc[:,:2]=-1e8;sc[:,-2:]=-1e8
    E=np.where((orbit<=38)&(X[:,1]>710)&(X[:,0]<524))[0]
    if len(E):
       sc[E]+=(.00030*(orbit[E]==38)+100)[:,None]
    else:
       low=(X[:,1]>710)
       sc[low&(orbit==39)&(X[:,0]<535)]+=.0089
       sc[low&(orbit==40)&(X[:,0]<542)]+=.0076
       sc[low&(orbit==41)&(X[:,0]<565)]+=.0064
       sc[low&(orbit==42)&(X[:,0]<565)]+=.0058
       sc[low&(orbit<=38)&(X[:,0]<600)]+=.0027
       sc-=.000016*np.abs(t-center[:,None]*1024)
    e,k=np.unravel_index(sc.argmax(),sc.shape)
    m=int(round(t[e,k]))
    if len(E):
       guide,_=constrained(X)
       d=round(300.*float(guide[e]-home[e]))
       lo=int(np.sum((X[:,1]<640)&(orbit<=38)))-1
       m=(577 if orbit[e]==38 else 566)+max(-14,min(14,d))-min(15,lo*5)
    elif 39<=orbit[e]<=42 and X[e,1]>710 and X[e,0]<530:
       q=min(34,max(0,int(-raw*2300)))
       m=max(548,min(636,round(1024*home[e]-78)-q))
    if not X[e,0]<m<X[e,1]:
        e=int(np.diff(X,axis=1).argmax());m=int(X[e].sum()//2)
    assert X[e,0]<m<X[e,1]
    return int(e),m
def check(c,x,n):
    try:return classify(c,x,False,n)
    except AssertionError:return c.scan(x,n)[0],None,None,(0,np.zeros(5))
def worker(args):
    path,t,X,prev=args;started=time.process_time()
    c=Quick(X);p=path/f'n{t}'
    tag=path/f'n{t[:-1]}.npy' if t else path/'init.npy'
    x=np.load(tag)
    prior=tag.with_suffix('.center')
    target=np.fromfile(prior,'<f8') if prior.exists() else home
    modify(x,target,hold=False)
    y=frozen(c,x,3,.59)
    raw=c.scan(y,24)[0]
    ok,v=0,np.zeros(5)
    best=y;r0=raw;z='f';savec=target
    if raw>.00117:
        raw,w,q,(ok,v)=check(c,y,31);r0=raw
    low=int(np.sum(X[:,1]<680))-1
    dofull=(raw>-.0031 or (t.endswith('1') and raw>-.0092) or (raw>-.016 and low>=3) or (len(t)>0 and len(t)%6==0 and raw>-.036))
    if len(t)>=11 and t.endswith("0") and prev<-.002 and raw<-.00185 and len(t)%4!=0:dofull=False
    if ok!=1 and dofull:
       z='r'
       if len(t)>=5 and not prior.exists():
            guide,en=constrained(X)
            target=home*.40+guide*.60
            savec=target;y=modify(y,target)
       if len(t)>=6:
          y=shifted_refine(c,y,4)
          savec=center.copy()
       else:y=refine(c,y,4)
       raw,w,q,(ok,v)=check(c,y,35);r0=raw;best=y
    if ok!=1 and r0>-.00033 and z=='r':
       z='m'
       y=refine(c,y,5,skip=3)
       raw,w,q,(ok,v)=check(c,y,44);r0=raw;best=y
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
