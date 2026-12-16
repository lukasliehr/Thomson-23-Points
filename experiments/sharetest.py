"""Replay or generate the 256 hull-cell exclusions using a universal area correction."""
from bulk import *
import table
import lzma,struct
def extra(d,weight):
    pp=table.polynomials(d)
    f=json.loads(Path('../faces/shared.json').read_text())['F']
    assert d==6 and len(f)==7 and all(type(x)==int for x in f)
    c=[Q(0)]*14;c[0]=1
    x,y=[Q(1)],[Q(22,13),Q(-25,13)]
    for h in f:
        for i,k in enumerate(x):
            c[2*i+1]+=k*2*Q(weight,100)*h/(10**12)
        z=[Q(0)]*(len(y)+1)
        for i,k in enumerate(y):
            z[i]+=Q(44,13)*k
            z[i+1]-=Q(50,13)*k
        for i,k in enumerate(x):z[i]-=k
        x,y=y,z
    return [c]+pp[1:]
@functools.lru_cache(None)
def tables(types,depth,weight):
    clean,count=coeff(types,depth)
    a=table.polynomials
    try:
        extra_cached=extra(6,weight)
        table.polynomials=lambda d:extra_cached
        t,n=table.table(6,depth,types[-1:])
    finally:table.polynomials=a
    assert n==count
    out=(ct.c_int64*len(clean))(*clean)
    out[-len(t):]=t[:]
    return out,count
types=tuple(table_types(.3122,.53,.808,.338,.515))
def check(A,w,b):
    assert len(b)==2*sum(RANKS)*23 and 0<=w<=100
    assert np.all(A==A.T) and np.all(A.diagonal()==0) and set(A.ravel())=={0,1}
    assert int(A.sum())==126
    assert np.all((A@A)[A>0]==2)
    assert w in (0,10,23,30,45,55,65,75)
    tab,n=tables(types,5,w)
    score=kernel()[1](6,n,len(types),tab,domains(A,types).tobytes(),RANKS,b,None)
    return Q(score,1<<42)-U
GS=dict(graphs('pilot',8))
def replay():
    raw=lzma.decompress(Path('shared.xz').read_bytes())
    size=2*sum(RANKS)*N+1
    assert len(raw)==size*len(GS) and list(GS)==list(range(256))
    hist=collections.Counter();M=Q(1000)
    for k,A in GS.items():
        w=raw[k*size]
        if w==255:continue
        v=check(A,w,raw[k*size+1:(k+1)*size])
        assert v>0
        hist[w]+=1;M=min(v,M)
    assert sum(hist.values())==256
    print('PASS',sum(hist.values()),'of',len(GS),'hull cells. Weights in hundredths',sorted(hist.items()),'minimum strict margin',M,flush=True)
def generate():
    lib=ct.CDLL('./project.so')
    lib.minimize.argtypes=kernel()[0].argtypes;lib.minimize.restype=ct.c_double
    F=np.array(json.loads(Path('../faces/shared.json').read_text())['F'])/10**12
    old=dict(json.loads(Path('verified.json').read_text()))
    saved={};best={}
    for w in [45,65,23,0,55]:
        v=np.ascontiguousarray(2*w/100*F)
        lib.set(ct.c_void_p(v.ctypes.data))
        for i,A in GS.items():
            if i in saved:continue
            if w==0 and i not in old:continue
            V=np.empty((sum(RANKS),N))
            grid=np.ascontiguousarray(np.array(types,float)[domains(A,types)])
            if w==0:buf=bytes.fromhex(old[i])
            else:
                score=lib.minimize(grid.ctypes.data,V.ctypes.data,350,460,760,.025,3)
                buf=pack(V)
            if buf is None:continue
            z=check(A,w,buf)
            best[i]=max(float(z),best.get(i,-1.))
            if z>0:saved[i]=bytes([w])+buf
        print(w,len(saved),min(best.values()),flush=True)
    print('left',[(i,round(v,5)) for i,v in best.items() if i not in saved],flush=True)
    Path('shared.xz').write_bytes(lzma.compress(b''.join(saved.get(i,bytes([255])*(1+2*sum(RANKS)*N)) for i in GS)))
if __name__=='__main__':
    if len(sys.argv)>1:generate()
    replay()
