"""Generate candidate orbit-37 exclusions. Only directed checks can publish a leaf."""
from turn import *
from tree import save
import mtree
def split(c,x):
    opts=profile(c,x);X=c.X
    early=[i for i in opts if orbit[i]<=38 and X[i,1]>719 and X[i,0]<610]
    if early:
        e=max(early,key=lambda i:opts[i][1]+(.00018 if orbit[i]==38 else 0))
    elif opts:
        e=max(opts,key=lambda i:opts[i][1]-.000026*abs(opts[i][0]-center[i]*1024))
    else:
        e=int(np.argmax(X[:,1]-X[:,0]))
        return [e,int(X[e].sum()//2)]
    m=opts[e][0]
    assert X[e,0]<m<X[e,1]
    return [int(e),int(m)]
def worker(args):
    path,t,X,prev=args;started=time.process_time()
    c=Quick(X);p=path/f'n{t}'
    tag=path/f'n{t[:-1]}.npy' if t else path/'init.npy'
    x=np.load(tag,allow_pickle=False)
    prior=tag.with_suffix('.center')
    target=np.fromfile(prior,'<f8') if prior.exists() else home
    modify(x,target,hold=False)
    moved=False
    if not prior.exists() and -.0058<prev<-.00044:
       guide,en=constrained(X)
       r=float(os.getenv('FRAC',.64))
       target=home*(1-r)+guide*r
       x=modify(x,target)
       moved=True
    r0=-1e9;ok=0;best=None
    for j in range(2):
       x=refine(c,x,5 if moved or j or prev>-.00032 else 4)
       y,w,q,ret=classify(c,x,False,37 if j==0 else 41)
       if y>r0:best=x;r0=y
       ok,v=ret
       if ok==1:break
       if not moved and y<.00012:break
       if moved and y<-.00145:break
    if ok==1:
       save(p.with_suffix('.bin'),np.r_[w,q].astype('<i4').tobytes())
       action=None
    else:
       action=split(c,best)
       np.save(p.with_suffix('.npy'),best)
       if moved or prior.exists():save(p.with_suffix('.center'),target.astype('<f8').tobytes())
    row=[action,float(r0),float(v[0]),time.process_time()-started]
    save(p.with_suffix('.json'),json.dumps(row).encode())
    return row
def run(a,b,tag,seed,jobs):
    os.environ.setdefault("H","52");os.environ.setdefault("B","22");os.environ.setdefault("G","85");os.environ.setdefault("ITS",".73")
    X=hot(37,a,b,offsets(37,0))
    assert np.all(X[orbit==37,0]==633-b) and np.all(X[orbit==38,0]==635-b) and X[r0[37],1]==633-a
    mtree.worker=worker
    mtree.run_tree(X,np.load(seed),tag,jobs,int(os.getenv("DEPTH","50")),int(os.getenv("LIMIT","12000")))
if __name__=="__main__":
 run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]))
