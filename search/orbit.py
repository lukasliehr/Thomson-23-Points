"""Interval trees for an asymmetric lower bound at a freshly proved stage."""
from short import *
from flight import R2,make
R5=[400,400,410,438,432,456,494,552,570,622,611]
def rootnew(k,f,T=R2):
    X=make(k,f,T)
    return Path('trees')/f'orb{k}_{T[k-37]}_{f}',X,np.fromfile(f'roots/r{k}_235_280.bin','<i4')
def trigger(arg):
    path,t,X,prev=arg
    st=time.process_time()
    w=np.fromfile(path/f'n{t[:-1]}.bin','<i4') if t else np.fromfile(path/'init','<i4')
    c=Linear(X);ok=False;v=np.zeros(5)
    os.environ['ITS']=os.environ.get('ITS1','.58')
    raw,w=c.fit(w,5,0)
    if raw>.00036:ok,v=tree.certify(w,X)
    if not ok and raw>-.00165:
        os.environ['ITS']=os.environ.get('ITS2','.76')
        raw,w=c.fit(w,5,1)
        if raw>.00008:ok,v=tree.certify(w,X)
    if not ok and raw>-.00016 and len(t)>10:
        os.environ['ITS']='.91'
        raw,w=c.fit(w,6,1)
        if raw>.000065:ok,v=tree.certify(w,X)
    action=None if ok else higher.split(c,w)
    tree.save(path/f'n{t}.bin',w.tobytes());row=[action,float(raw),float(v[0]),time.process_time()-st]
    tree.save(path/f'n{t}.json',json.dumps(row).encode())
    return row
if __name__=="__main__":
    tree.fit_one=trigger
    tree.run([rootnew(int(sys.argv[1]),int(sys.argv[2]),R2 if len(sys.argv)==5 else R5)],int(sys.argv[3]),depth=42,limit=int(sys.argv[4]))
