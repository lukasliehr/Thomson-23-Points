"""Comparison of one-sided charged panels with the two-directional exclusions."""
from short import *
R1=[380,340,388,414,390,420,444,495,520,575,560]
R2=[380,380,388,414,410,438,476,530,552,604,594]
R3=[418,414,422,481,457,480,536,556,582,624,618]
R4=[450,455,465,495,498,514,550,570,590,628,620]
def make(k,h,bounds):
    X=np.tile([319,828],(63,1))
    X[:,0]=np.array(bounds)[orbit-37]
    X[r0[k],1]=h
    return X
def run(args):
    k,lo,hi,cc=args
    b=np.maximum(np.array([lo,lo+2]+[319]*9),[R1,R2,R3,R4][cc])
    X=make(k,hi+(2 if k==38 else 0),b)
    if np.any(X[:,0]>=X[:,1]):return
    label=f's{cc}_{k}_{lo}_{hi}'
    w=np.fromfile(f'roots/r{k}_235_280.bin','<i4')
    st=time.process_time()
    for p,r in enumerate([0,2,4,6,9,12,16,24,30]):
        Z=X.copy()
        order=[e for j in range(37,44)for e in range(63)if orbit[e]==j and e!=r0[k]]
        Z[order[:r],0]=np.maximum(Z[order[:r],0],588)
        c=Linear(Z)
        raw,w=c.fit(w,5,0)
        if p==0:w.tofile(f"roots/{label}.bin")
        if raw>-.003:
            raw,w=c.fit(w,5,1)
        ok,v=tree.certify(w,Z) if raw>.00004 else (0,[0,0])
        print(label,r,round(raw,6),int(ok),round(v[0],6),round(time.process_time()-st,3),flush=True)
        if ok:return
if __name__=="__main__":
    os.environ['ITS']='.69'
    order=[(k,lo,hi,cc)for cc in [1,2,3]for lo,hi in [(380,415),(415,445),(445,480),(480,507),(507,528)]for k in (38,37)]
    with mp.Pool(int(sys.argv[1])) as pool:
        pool.map(run,order,chunksize=1)
