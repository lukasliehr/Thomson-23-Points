"""Higher-trigger proof using previously certified orbit bounds and the preceding maximum comparison."""
from overlap import *
from rate import Rate
def split(c,w,X,ob=125):
    e,m=higher.split(c,w)
    if np.min(X[orbit<39,1])>=670:
        opts=c.points(w)
        prior=np.array([633-ob,635-ob])
        remaining=[int(i)for i in np.flatnonzero(orbit<39) if X[i,0]<prior[orbit[i]-37]]
        if remaining and all(i in opts for i in remaining):
            e=max(remaining,key=lambda r:opts[r][1]+(.000020 if orbit[r]==37 else 0))
            m=opts[e][0]
            m=max(550,min(m,605)) if len(remaining)>2 else int(prior[orbit[e]-37])
    return int(e),int(m)
def worker(arg):
    path,t,X,prev=arg
    st=time.process_time();level,k=map(int,path.name.split('_')[1:])
    ob={150:125,180:150,220:180,270:220}[level]
    if np.all(X[orbit==37,0]>=633-ob) and np.all(X[orbit==38,0]>=635-ob):
        row=[None,0.,0.,0.]
        tree.save(path/f'n{t}.bin',b'prior')
        tree.save(path/f'n{t}.json',json.dumps(row).encode())
        return row
    w=np.fromfile(path/f'n{t[:-1]}.bin','<i4') if t else np.fromfile(path/'init','<i4')
    c=Rate(X);ok=False;v=np.zeros(5)
    if not t:ok,v=tree.certify(w,X)
    if ok:raw=v[1]
    else:
        for i,raw,w in c.fit(w):
            if raw>[0,0,0,.00115,0,.00036,0,.000075][i]:
                ok,v=tree.certify(w,X)
                if ok:break
            if raw<(-.00195 if i==3 else -.00038):break
    action=None if ok else split(c,w,X,ob)
    tree.save(path/f'n{t}.bin',w.tobytes());row=[action,float(raw),float(v[0]),time.process_time()-st]
    tree.save(path/f'n{t}.json',json.dumps(row).encode())
    return row
def newcases(L):
    ans=[]
    for k in range(39,48):
        X=shapeM(k,L)
        if np.any(X[:,0]>=X[:,1]):continue
        from0=Path(f"roots/ov_{k}_-1_420.bin")
        w=np.fromfile(from0 if from0.exists() else f'roots/d483_{k}_150_420.bin','<i4')
        ans.append((Path(f"trees/march_{L}_{k}"),X,w))
    return ans
if __name__=="__main__":
    tree.fit_one=worker
    tree.run(newcases(int(sys.argv[1])),int(sys.argv[2]),depth=42,limit=int(sys.argv[3]))
