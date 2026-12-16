"""Joint numerical warm start and Schur iteration. No objective or optimizer status is used to accept a leaf."""
from search import *
from prices import frozen,refine,profile
from scanner import Scanner
import search
def initial(path,t):
    p=path/f'n{t[:-1]}.npy' if t else path/'init.npy'
    x=np.load(p,allow_pickle=False)
    pp=p.with_suffix('.center')
    target=np.fromfile(pp,'<f8') if pp.exists() else home
    modify(x,target,hold=False)
    return x,target
def pivot(c,x):
    opts=profile(c,x);X=c.X
    early=[i for i in opts if orbit[i]<=38 and X[i,1]>719 and X[i,0]<610]
    if early:
        e=max(early,key=lambda i:opts[i][1]+(.00020 if orbit[i]==38 else 0)-.00002*abs(opts[i][0]-center[i]*1024))
    elif opts:
        e=max(opts,key=lambda i:opts[i][1]-.000033*abs(opts[i][0]-center[i]*1024))
    else:
        e=int(np.argmax(X[:,1]-X[:,0]))
        return [e,int(X[e].sum()//2)]
    m=opts[e][0]
    if e in early and m>680:m=int((X[e,0]+center[e]*1024)/2)
    assert X[e,0]<m<X[e,1]
    return [int(e),int(m)]
def worker(args):
    path,t,X,prev=args;started=time.process_time();depth=len(t)
    c=Scanner(X);p=path/f'n{t}'
    x,target=initial(path,t)
    ok=0;r0=-1e9;best=None;v=np.zeros(5)
    y=frozen(c,x,4,.65)
    price=c.scan(y,29)[0]
    ok=0
    if price>.00035:
        price,w,q,(ok,v)=classify(c,y,False,35)
    r0=price;best=y;anchor=target
    if ok!=1 and (price>-.0023 or depth>=11 or depth%4==0):
        move=target is home and (depth>=13 or price>-.0023 and depth>=7)
        if move:
           est,en=constrained(X)
           center0=.64*est+.36*home
           y=modify(y,center0)
        else:center0=target
        for j in range(2):
           phase=(4 if move else 3) if j==0 else 5
           y=refine(c,y,phase)
           price,w,q,(ok,v)=classify(c,y,False,34 if j==0 else 44)
           if price>r0 or ok==1:
              best=y;r0=price;anchor=center0
           if ok==1:break
           if j or price<(-.0008 if move else -.00014):break
    if ok==1:
       save(p.with_suffix('.bin'),np.r_[w,q].astype('<i4').tobytes())
       action=None
    else:
       modify(best,anchor,False)
       action=pivot(c,best)
       np.save(p.with_suffix('.npy'),best)
       if anchor is not home:save(p.with_suffix('.center'),anchor.astype('<f8').tobytes())
    row=[action,float(r0),float(v[0]),time.process_time()-started]
    save(p.with_suffix('.json'),json.dumps(row).encode())
    return row
if __name__=='__main__':
    search.worker=worker
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]))
