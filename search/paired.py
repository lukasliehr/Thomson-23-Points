"""Price the remaining maximum-score bands at a prescribed orbit-37 floor."""
from measure import *
from tree import certify
import multiprocessing as mp
def level(k,a,b,floor37=584):
    X=hot(k,a,b,offsets(38,0))
    X[orbit==37,0]=floor37
    X[orbit==38,0]=floor37+2
    return X
def cases(floor37=584):
    levels=[633-floor37]+[t for t in (60,76,100,150,420)if t>633-floor37]
    return [(k,a,b,floor37) for k in range(39,48) for a,b in zip(levels,levels[1:])]
def test_one(item):
    k,a,b,f=item; z=f'd{f}_{k}_{a}_{b}';X=level(k,a,b,f)
    path=Path(f"roots/{z}.bin")
    st=time.process_time();c=Cube(X)
    if path.exists():w=np.fromfile(path,'<i4')
    else:
        w=warm(k)
        os.environ['ITS']='.8'
        raw,w=c.fit(w,6)
        w.tofile(path)
    ok,v=certify(w,X)
    print("case",z,ok,round(v[1],7),round(v[0],8),round(time.process_time()-st,3),flush=True)
if __name__=="__main__":
    with mp.Pool(int(sys.argv[1])) as pool:
       pool.map(test_one,cases(int(sys.argv[2])),chunksize=1)
