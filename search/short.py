"""Small far panels with the same interval replay as the high tests."""
from reverse import *
import higher
def worker(args):
    path,t,X,prev=args;started=time.process_time()
    w=np.fromfile(path/f'n{t[:-1]}.bin','<i4') if t else np.fromfile(path/'init','<i4')
    c=Linear(X);ok=False;v=np.zeros(5)
    if not t:ok,v=tree.certify(w,X)
    if ok:raw=v[1]
    else:
        os.environ['ITS']=os.environ.get('ITS1','.65')
        raw,w=c.fit(w,5,0)
        if raw>.00032:ok,v=tree.certify(w,X)
        if not ok and raw>-.0023:
           os.environ['ITS']=os.environ.get('ITS2','.76')
           raw,w=c.fit(w,5,1)
           if raw>.00009:ok,v=tree.certify(w,X)
        if not ok and raw>-.0002:
           os.environ['ITS']='.91'
           raw,w=c.fit(w,6,1)
           if raw>.000065:ok,v=tree.certify(w,X)
    action=None if ok else higher.split(c,w)
    tree.save(path/f'n{t}.bin',w.tobytes());row=[action,float(raw),float(v[0]),time.process_time()-started]
    tree.save(path/f'n{t}.json',json.dumps(row).encode())
    return row
def base38(c):
    X=np.tile([319,828],(63,1))
    X[:,0]=np.array([319,319,319,330,319,330,345,410,440,510,465])[orbit-37]
    X[r0[38],1]=c
    return Path('trees')/f'far38_{c}',X,np.fromfile('roots/r38_280_420.bin','<i4')
if __name__=="__main__":
    tree.fit_one=worker
    tree.run([base38(int(sys.argv[1]))],int(sys.argv[2]),depth=40,limit=int(sys.argv[3]))
