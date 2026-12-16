"""Re-use proposals from the broader tree. Reverify every old leaf at the new score bound."""
from cap import *
import shutil
warm=Path('mtree/a150')
def reserve(X,dest):
    path=Path(f"mtree/{dest}")
    if (path/'root').exists():return
    path.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(warm/'init.npy',path/'init.npy')
    def cover(X,t):
       a=warm/f'n{t}.json'
       if not a.exists():return
       action,raw,v,sec=json.loads(a.read_bytes())
       if action is None:return
       e,m=action
       assert X[e,0]<m<X[e,1]
       for ext in ('.npy','.center','.json'):
           f=a.with_suffix(ext)
           if f.exists():shutil.copyfile(f,path/f.name)
       for k in (0,1):
           y=X.copy();y[e,k]=m;cover(y,t+str(k))
    cover(X,'')
    X.astype('<i4').tofile(path/'root')
def capped_worker(args):
    path,t,X,prev=args
    old=warm/f'n{t}.bin'
    if old.exists():
        start=time.process_time()
        z=np.fromfile(old,'<i4')
        assert len(z)==5897
        ok,v=verify_cov(X,z[:4952],z[4952:])
        if ok==1:
           save(path/f'n{t}.bin',z.tobytes())
           row=[None,float(v[1]),float(v[0]),time.process_time()-start]
           save(path/f'n{t}.json',json.dumps(row).encode())
           return row
    return lite.worker(args)
if __name__=='__main__':
    os.environ.setdefault("DELTA","4")
    os.environ.update(dict(H='52',B='22',G='85'))
    lite.pivot=choose
    mtree.worker=capped_worker
    a,b,v,tag,jobs=sys.argv[1:]
    X=capped(int(a),int(b),int(v));reserve(X,tag)
    mtree.run_tree(X,np.load(warm/'init.npy'),tag,int(jobs),int(os.getenv("DEPTH","62")),int(os.getenv("LIMIT","12000")))
