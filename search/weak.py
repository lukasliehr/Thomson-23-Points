"""Refine unresolved prefixes using the improved floors and dyadic thresholds."""
from diff import *
if os.getenv("TUNED")=="1":
    from tuned import Rate
    os.environ.setdefault("MASK","1")
    os.environ.setdefault("CYCLE",".77")
def fork(c,w):
    X=c.X
    opts=c.points(w)
    valid=[e for e,(m,s) in opts.items() if X[e,1]>680 and X[e,0]<=550 and m<=695]
    if valid:
        e=max(valid,key=lambda i:opts[i][1]+(.00005 if orbit[i]<=40 else 0))
        m=max(min(opts[e][0],615),550)
        if X[e,0]+17<m<X[e,1]-17:
            return int(e),int(m)
    return higher.split(c,w)
def direct_one(arg):
    path,t,X,prev=arg
    st=time.process_time();w=np.fromfile(path/f'n{t[:-1]}.bin','<i4') if t else np.fromfile(path/'init','<i4')
    c=Rate(X);ok=False;v=np.zeros(5)
    for i,raw,w in c.fit(w):
        if raw>[0,0,0,.00115,0,.00036,0,.000065][i]:
            ok,v=tree.certify(w,X)
            if ok:break
        if raw<(-.00195 if i==3 else -.00038):break
    action=None if ok else fork(c,w)
    tree.save(path/f'n{t}.bin',w.tobytes());row=[action,float(raw),float(v[0]),time.process_time()-st]
    tree.save(path/f'n{t}.json',json.dumps(row).encode())
    return row
def all38(h,d=19):
    leaves,rem=partial(38,h,0,d)
    assert (len(leaves),len(rem))==(1686,280)
    return [(Path(f"trees/k38_{h}_{d}_{t}"),X,w)for t,X,w in rem]
def all37(h,v):
    return [(Path(f"trees/k37_{h}_{v}"),exterior(37,h,v),np.fromfile(f"roots/s1_37_480_507.bin",'<i4'))]
if __name__=="__main__":
    k,h,v,cpus,budget=map(int,sys.argv[1:])
    tree.fit_one=direct_one
    cases=all38(h)if k==38 else all37(h,v)
    tree.run(cases,cpus,depth=int(os.environ.get('DEPTH',60)),limit=budget)
