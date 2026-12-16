"""Apply the area polynomial to every admissible hull in two low-defect families."""
from sharetest import *
from multiprocessing import Pool
root=Path('../maps')
def cases(s):
    out=[]
    for i,line in enumerate((root/(s+'.g6')).read_bytes().splitlines()):
        A=adj(line)
        if max(A.sum(axis=1))<=8 and np.all((A@A)[A>0]==2):
            out.append((i,A))
    return out
def generate_one(arg):
    i,A=arg
    V=np.empty((sum(RANKS),N))
    grid=np.ascontiguousarray(np.array(types,float)[domains(A,types)])
    for w in (45,65,23):
        v=np.ascontiguousarray(2*w/100*F)
        lib.set(ct.c_void_p(v.ctypes.data))
        score=lib.minimize(grid.ctypes.data,V.ctypes.data,148,280,370,.025,3)
        if score<=0:continue
        buf=pack(V)
        if buf is not None and check(A,w,buf)>0:return bytes([w])+buf
    return bytes([255])*(1+2*sum(RANKS)*N)
def assess(s,mode):
    C=cases(s)
    if mode=='new':
        global lib,F
        lib=ct.CDLL('./project.so')
        lib.minimize.argtypes=kernel()[0].argtypes;lib.minimize.restype=ct.c_double
        F=np.array(json.loads(Path('../faces/shared.json').read_text())['F'])/10**12
        for w in [45,65,23]:tables(types,5,w)
        import multiprocessing as mp
        with mp.get_context('fork').Pool(9) as pool:
            raw=pool.map(generate_one,C,chunksize=8)
        Path(s+'.xz').write_bytes(lzma.compress(b''.join(raw)))
    raw=lzma.decompress(Path(s+'.xz').read_bytes())
    size=2*sum(RANKS)*N+1
    assert len(raw)==size*len(C)
    stat=collections.Counter();cnt=collections.Counter();marg=1000;left=[]
    for k,(i,A) in enumerate(C):
        key=(int((A.sum(1)==4).sum()),int(max(A.sum(1))))
        cnt[key]+=1
        w=raw[k*size]
        if w==255:
            if key==(0,6):left.append(i)
            continue
        v=check(A,w,raw[k*size+1:(k+1)*size])
        assert v>0
        stat[key]+=1;marg=min(marg,v)
    assert (len(C),sum(stat.values()))==dict(small=(2418,537),min5=(1893,612))[s]
    print(s,len(C),'verified',sum(stat.values()),'margin',marg,flush=True)
    for k in sorted(cnt):print(k,cnt[k],stat[k])
    print('fullerenes still open',left,flush=True)
if __name__=='__main__':
    for s in ['small','min5']:assess(s,sys.argv[1] if len(sys.argv)>1 else 'check')
