"""Automatic active-point refinement plus per-box angular recentering."""
from hybrid import *
from adaptive import frozen
from advanced import shifted_refine
r0idx=int(r0[37])
def check(c,y,n=34,extra=False):
    price,w,q,(ok,v)=classify(c,y,False,n)
    if extra and ok==0 and price>.00010:
       for inc in (740,2350):
          w0=w.copy();w0[-42:]+=inc
          ok,v=verify_cov(c.X,w0,q)
          if ok==1:w=w0;break
    return price,w,q,(ok,v)
def worker(args):
    path,t,X,prev=args;started=time.process_time();depth=len(t)
    c=Scanner(X);p=path/f'n{t}'
    x,target=initial(path,t)
    ok=0;r0=-1e9;best=None;v=np.zeros(5)
    y=frozen(c,x,3,.60)
    price=c.scan(y,29)[0]
    if price>.00032:
        price,w,q,(ok,v)=check(c,y)
    r0=price;best=y;anchor=target
    if ok!=1 and (price>-.0023 or depth>=10 and depth%2==0 or depth%4==0):
        move=(target is home or abs(target[r0idx]-home[r0idx])<.038) and (depth>=12 or price>-.0023 and depth>=7)
        if move:
           est,en=constrained(X)
           center0=.64*est+.36*home
           y=modify(y,center0)
        else:center0=target
        for j in range(2):
           phase=(4 if move else 3) if j==0 else 5
           y=shifted_refine(c,y,phase)
           price,w,q,(ok,v)=check(c,y,35 if j==0 else 44,j==1)
           if price>r0 or ok==1:
              best=y;r0=price;anchor=center.copy()
           if ok==1:break
           if j or price<(-.00056 if move else -.00011):break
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
    os.environ.setdefault("DELTA","4")
    search.worker=worker
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]))
