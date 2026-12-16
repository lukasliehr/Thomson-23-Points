"""Re-read one-box witnesses and verify against a graph6 list, with no numerical search."""
from census_test import *
import math,hashlib

def upper(n):
    # Treat each printed coordinate as an exact decimal, normalize to the sphere
    # and enclose from above each pair energy using integer square roots.
    scale=10**30
    def sqrtdown(x):
        return Q(math.isqrt(int(x*scale**2)),scale)
    xyz=[tuple(map(Q,r.split())) for r in Path(f'min{n}/0.txt').read_text().splitlines()]
    assert len(xyz)==n and all(len(x)==3 for x in xyz)
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    total=Q(0)
    for i,x in enumerate(xyz):
        for y in xyz[:i]:
            p=dot(x,y)
            den=sqrtdown(dot(x,x)*dot(y,y))
            if p<0: den+=Q(1,scale)
            total+=1/sqrtdown(2-2*p/den)
    assert total<U0[n]
    return (total*10**13).__ceil__()/10**13

def replay(job):
    n,th,m,out=job
    base=Path(out)
    stem=f'{n}-{th}-d{m}'
    raw=(base/f'{n}-d{m}.g6').read_bytes()
    keys=raw.splitlines()
    unseen=set(keys)
    assert len(unseen)==len(keys)>0
    u=np.triu_indices(n,1)
    count=[0,0]
    worst=Q(1)
    with gzip.open(base/(stem+'.gz'),'rb') as f:
        while key:=f.read(len(keys[0])):
            assert key in unseen
            unseen.remove(key)
            d=f.read(1)[0]
            assert d in (5,6)
            a=adj(key)
            assert len(a)==n and a.sum()==2*(3*n-6-m)
            assert 4<=min(a.sum(axis=0))<=max(a.sum(axis=0))<=6
            common=(a@a)[u]
            slots=np.where(a[u]>0,common==0,2+common).astype('u1').tobytes()
            v,_,_,rank=tables(n,th,d)
            buf=f.read(2*sum(rank)*n)
            bound=v(buf,slots)
            assert bound>U0[n]
            worst=min(worst,bound-U0[n])
            count[d-5]+=1
    unresolved=(base/(stem+'.left')).read_bytes().splitlines()
    assert len(unresolved)==len(unseen) and set(unresolved)==unseen
    return f'{stem} {len(keys)} {count[0]} {count[1]} {len(unseen)} {float(worst):.10g} {hashlib.sha256(raw).hexdigest()}'
if __name__=='__main__':
    assert sys.byteorder=='little'
    workers=int(sys.argv[1])
    cfg=[tuple(map(int,s.split(','))) for s in sys.argv[2:]]
    for n in sorted(set(n for n,th in cfg)):
        print(f'N={n} upper={upper(n):.13f} cutoff={float(U0[n]):.9f}',flush=True)
    jobs=[(n,t,m,OUT) for n,t in cfg for m in MISSES]
    print('file total degree5 extra6 open worst_margin input_sha256',flush=True)
    with mp.Pool(workers) as pool:
        for line in pool.imap(replay,jobs): print(line,flush=True)
