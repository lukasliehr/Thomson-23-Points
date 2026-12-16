"""Generate ordinary high-score witnesses with inexpensive early tests on loose boxes."""
from tiers import *
from tree import save,certify
def worker(args):
    path,t,X,prev=args;started=time.process_time()
    w=np.fromfile(path/f'n{t[:-1]}.bin','<i4') if t else np.fromfile(path/'init','<i4')
    c=Cube(X);ok=False;v=np.zeros(5)
    if not t:ok,v=certify(w,X)
    if ok:raw=v[1]
    else:
        if t and prev<-.00065:
           os.environ['ITS']='.71'
           raw,w=c.fit(w,5,0)
           if raw>.00054:ok,v=certify(w,X)
        else:
           os.environ['ITS']='.75'
           raw,w=c.fit(w,5,1)
           if raw>.00009:ok,v=certify(w,X)
        if not ok and raw>-.0007:
           os.environ['ITS']='.93'
           raw,w=c.fit(w,6,1)
           if raw>.00009:ok,v=certify(w,X)
    action=None if ok else higher.split(c,w)
    save(path/f'n{t}.bin',w.tobytes());row=[action,float(raw),float(v[0]),time.process_time()-started]
    save(path/f'n{t}.json',json.dumps(row).encode())
    return row
if __name__=='__main__':
 tree.fit_one=worker
 order=roots(int(sys.argv[1]))
 tree.run(order,int(sys.argv[2]),depth=int(os.getenv("DEPTH",42)),limit=int(sys.argv[3]))
