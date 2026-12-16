"""Accelerate late branches by prioritizing third-orbit low alternatives."""
from lite import *
import lite
def choose(c,x):
    X=c.X
    early=(orbit<=38)&(X[:,1]>719)&(X[:,0]<610)
    if np.any(early):
       return pivot(c,x)
    raw=c.scan(x,21)[0]
    for k,target,base0 in [(39,595,560),(40,617,572),(41,632,590),(42,636,600)]:
       choices=np.flatnonzero((orbit==k)&(X[:,0]<base0)&(X[:,1]>719))
       if not len(choices):continue
       opts=profile(c,x)
       e=int(max(choices,key=lambda e:opts.get(e,(0,0))[1]-.00003*(1024*center[e]-target)))
       m=target-max(0,min(24,int((-raw-.0004)*11000)))
       assert X[e,0]<m<X[e,1]
       return [e,m]
    return pivot(c,x)
if __name__=='__main__':
    os.environ.setdefault("DELTA","4")
    lite.pivot=choose
    search.worker=worker
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]))
