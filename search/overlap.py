"""Numerical pilot of the overlap between a higher score and the previous cutoff failure."""
from orbit import *
def shapeM(k,L=150,b=420,low=R2):
    X=shape_reverse(k,L,b)
    X[:,0]=np.maximum(X[:,0],np.array(low)[orbit-37])
    X[orbit==37,0]=max(633-L,low[0])
    X[orbit==38,0]=max(635-L,low[1])
    return X
def mprobe(item):
    k,r,b=item
    X=shapeM(k,150,b)
    assert np.all(X[:,0]<X[:,1])
    if r>=0:X[r,1]=508+2*int(orbit[r]==38)
    fn=Path('roots')/f'ov_{k}_{r}_{b}.bin'
    w=np.fromfile(f'roots/d483_{k}_150_420.bin','<i4')
    st=time.process_time()
    c=Linear(X)
    if fn.exists():
        w=np.fromfile(fn,'<i4')
        z=c.sample(c.s.setup(w),33)[0]
    else:
        z,w=c.fit(w,5,0)
        tree.save(fn,w.tobytes())
    ok,v=tree.certify(w,X) if z>.00004 else (0,[0,0])
    print("test",k,r,b,-1 if r<0 else orbit[r],round(z,6),int(ok),round(v[0],6),round(time.process_time()-st,3),flush=True)
if __name__=="__main__":
    os.environ['ITS']='.66'
    order=[(k,int(r),b)for k in range(39,46)for b in (420,180)for r in [-1,*np.flatnonzero(orbit<39)]]
    with mp.Pool(int(sys.argv[1])) as pool:
        pool.map(mprobe,order,chunksize=1)
