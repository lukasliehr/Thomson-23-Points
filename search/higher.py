"""Resolve all high-score alternatives under a new floor on orbit 38."""
import tree
from tier import *
def split(c,w):
 opts=c.points(w);X=c.X
 good=[e for e,(m,score) in opts.items() if score>.000055 and X[e,1]-X[e,0]>65 and X[e,0]<=663 and X[e,1]>=669]
 if not good:good=list(opts)
 if good:
    e=max(good,key=lambda r:opts[r][1]+(.000020 if orbit[r]==37 else 0))
    m=opts[e][0]
    if X[e,0]<500:m=max(536,min(615,m))
    m=max(X[e,0]+17,min(X[e,1]-17,m))
 else:
    e=int((X[:,1]-X[:,0]).argmax());m=int(X[e].sum()//2)
 assert X[e,0]<m<X[e,1]
 return int(e),int(m)
def fit_one(arg):
    path,t,X,prev=arg
    st=time.process_time();k,a,b=map(int,path.name.split('_')[1:])
    w=np.fromfile(path/f'n{t[:-1]}.bin','<i4') if t else np.fromfile(path/'init','<i4')
    q=Cube(X);ok=False;v=np.zeros(5)
    if not t:ok,v=certify(w,X)
    if ok:raw=v[1]
    else:
       for j in range(2 if t else 3):
          frac=.66 if b<100 else .88
          raw,w=opt(q,w,5 if b<100 else 6,frac+(.19 if j else 0))
          if raw>.00011:ok,v=certify(w,X)
          if ok or t and raw<-.00008 or b<100 and raw<-.00028:break
    action=None if ok else split(q,w)
    save(path/f'n{t}.bin',w.tobytes());row=[action,float(raw),float(v[0]),time.process_time()-st]
    save(path/f'n{t}.json',json.dumps(row).encode())
    return row
