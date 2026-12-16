"""A union test for every insertion choice on a fixed smaller core.
Run from experiments/ with tables on the Python path."""
from corecells import *
@functools.lru_cache(None)
def combined(w):
    # types 0-5 are as before. Type 6 is an unordered pair of added labels.
    # Type 7 is the union on an added-to-core pair.
    groups=types[:5]+((Q(-1),Q('.517')),)
    tab,count=tables(types,5,w)
    other,_=coeff(groups,5)
    spt,_=tables(types[:5]+((Q('.68'),Q('.808')),),5,w)
    r=7*count
    values=[]
    for i in range(6):values+=2*tab[i*r:(i+1)*r]
    values+=2*other[5*r:]+other[5*r:]+spt[5*r:]
    assert len(values)==16*r
    return (ct.c_int64*len(values))(*values),count*2
def checkcore(A,n,w,buf):
    assert len(buf)==2*sum(RANKS)*23 and w in (23,45,65)
    t,k=combined(w)
    slots=domains(A,types)
    slots[J>=n]=7
    slots[I>=n]=6
    val=kernel()[1](6,k,8,t,slots.tobytes(),RANKS,buf,None)
    return Q(val,1<<42)-U
def process(n,make):
    if make:
        lib=ct.CDLL('./insert.so')
        lib.minimize.argtypes=kernel()[0].argtypes;lib.minimize.restype=ct.c_double
        F=np.array(json.loads(Path('../faces/shared.json').read_text())['F'])/10**12
        vals=[]
        for A in samples(n):
            grid=np.ascontiguousarray(np.array(types,float)[domains(A,types)])
            grid[J>=n,:]=[-1,2]
            grid[I>=n,:]=[-1,.517]
            for w in [45,65,23]:
                v=np.ascontiguousarray(2*w/100*F)
                lib.set(ct.c_void_p(v.ctypes.data))
                V=np.empty((sum(RANKS),N))
                score=lib.minimize(grid.ctypes.data,V.ctypes.data,350,460,760,.025,3)
                buf=pack(V)
                if buf and checkcore(A,n,w,buf)>0:
                    vals.append(bytes([w])+buf);break
            else:vals.append(bytes([255])*(1+2*sum(RANKS)*N))
        Path('core%d.xz'%n).write_bytes(lzma.compress(b''.join(vals)))
    raw=lzma.decompress(Path('core%d.xz'%n).read_bytes())
    size=2*sum(RANKS)*N+1
    gs=samples(n)
    assert len(raw)==size*len(gs) and len(gs)==72
    good=0;worst=1000
    for i,A in enumerate(gs):
        w=raw[i*size]
        if w==255:continue
        z=checkcore(A,n,w,raw[i*size+1:i*size+size])
        assert z>0
        worst=min(worst,z);good+=1
    assert good==72
    print('PASS n',n,good,'of',len(gs),'min margin',worst,flush=True)
if __name__=='__main__':
    for n in range(19,23):process(n,len(sys.argv)>1)
