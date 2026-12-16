"""Numerical proposal plus independent exact checks. Run after build.py."""
from exact import *
from fit import libs
def solve(args):
    i,A=args
    V=np.empty((sum(RANKS),N))
    grid=np.ascontiguousarray(np.array(types,float)[domains(A,types)])
    values=[]
    for j,rule in enumerate(tab):
        idx=rule.slots(A)
        if idx is None:continue
        C=np.ascontiguousarray(rule.C[idx])
        C[A[I,J]==1,0]+=float(rule.offset(A))/63
        for steps in [(148,280,370)]:
            s=libs().minimize(grid.ctypes.data,V.ctypes.data,*steps,.025,3,C.ctypes.data)
            if s<=0:continue
            buf=pack(V)
            if buf is not None and rule.margin(idx,buf,A)>0:return bytes([j])+buf
    return bytes([255])+bytes(size)
if __name__=='__main__':
    family,file,workers=sys.argv[1:4];paths=sys.argv[4:];gs=cases(family)
    tab=[Rule(name) for name in paths]
    import multiprocessing as mp
    start=time.monotonic()
    out=[]
    with mp.get_context('fork').Pool(int(workers)) as pool:
        for i,row in enumerate(pool.imap(solve,gs,chunksize=8),1):
            out.append(row)
            if i%250==0:print(i,sum(r[0]!=255 for r in out),round(time.monotonic()-start,1),flush=True)
    Path(file).write_bytes(lzma.compress(b''.join(out)))
    print('Total',len(out),sum(r[0]!=255 for r in out),round(time.monotonic()-start,2),flush=True)
