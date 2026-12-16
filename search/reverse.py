"""Price maximum displacements from the outside inward."""
from linear import *
import tree
C0=np.array([633,635,645,664,677,678,715,716,726,734,734])
def shape_reverse(k,a,b,base=C0):
    X=np.tile([319,828],(63,1))
    X[:,0]=np.maximum(319,base[orbit-37]-b)
    X[r0[k],1]=base[k-37]-a
    return X
def trial(one):
    k,a,b=one; X=shape_reverse(k,a,b)
    if np.any(X[:,1]<=X[:,0]):return
    tag=f'r{k}_{a}_{b}';fn=Path('roots')/(tag+'.bin')
    os.environ['ITS']='.70'
    t=time.process_time();c=Linear(X)
    if fn.exists():
        w=np.fromfile(fn,'<i4')
        z=c.sample(c.s.setup(w),33)[0]
    else:
        z,w=c.fit(warm(k),6,0)
        tree.save(fn,w.tobytes())
    ok,v=tree.certify(w,X) if z>0 else (0,[0,0])
    print("test",k,a,b,round(z,6),int(ok),round(v[0],6),round(time.process_time()-t,3),flush=True)
if __name__=="__main__":
    limits=[(280,420),(235,280),(210,235),(180,210),(150,180),(125,150)]
    with mp.Pool(int(sys.argv[1])) as pool:
        pool.map(trial,[(k,a,b) for a,b in limits for k in range(37,48)],chunksize=1)
