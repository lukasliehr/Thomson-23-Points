"""Restrict a binary search to two final panels derived from the higher and trigger lemmas."""
from march import *
def exterior(k,h,v,low=R5):
    X=make(k,h,low)
    if k==37:X[orbit==38,0]=v
    return X
def cached(k):
    return Path('prefix_cache')/str(k)
def partial(k,h,v,d,low=R5):
    Q=exterior(k,h,v,low)
    p=cached(k)
    leaves=[];rem=[]
    def visit(t,X):
        f=p/f'n{t}.json'
        if not f.exists():
            rem.append((t,X,np.fromfile(p/f'n{t[:-1]}.bin','<i4')));return
        ok,e,m,raw,gap,elapsed=json.loads(f.read_bytes())
        if ok:leaves.append((t,X));return
        if len(t)>=d:rem.append((t,X,np.fromfile(p/f'n{t}.bin','<i4')));return
        for b in (0,1):
            if (X[e,0]<m if b else X[e,1]>m):
                x=X.copy();x[e,b]=(max(x[e,b],m)if b==0 else min(x[e,b],m));visit(t+str(b),x)
    visit('',Q)
    return leaves,rem
def trial0(args):
    k,h,t,X,w=args
    c=Rate(X);st=time.process_time();ok=0;v=np.zeros(5)
    for i,raw,w in c.fit(w):
        if raw>[0,0,0,.00115,0,.00036,0,.000075][i]:
            ok,v=tree.certify(w,X)
            if ok:break
        if raw<(-.00195 if i==3 else -.00038):break
    print(k,h,t,round(raw,7),ok,round(v[0],8),round(time.process_time()-st,3),flush=True)
if __name__=="__main__":
    import random
    L=[]
    for k,h,v in [(38,485,0),(38,510,0)]:
        roots,R=partial(k,h,v,19)
        print('cache',k,h,len(roots),len(R),flush=True)
        for t,X,w in sorted(R,key=lambda u:u[0])[:5]+random.Random(42).sample(R,min(28,len(R))):
            L.append((k,h,t,X,w))
    with mp.Pool(int(sys.argv[1])) as pool:
        pool.map(trial0,L,chunksize=1)
