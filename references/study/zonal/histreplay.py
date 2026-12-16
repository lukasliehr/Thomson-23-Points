"""Recheck every byte record in hist versus separate single-graph decoding and exact bounds."""
from histsweep import *
def slots_for(a,u,m):
    active=a[u].astype(bool)
    # A side of a quadrilateral face can be in at most one triangular face.
    # Require two length-two paths of such sides for any possible diagonal.
    edge=a.copy()
    edge[(a@a)>1]=0
    diag=(edge@edge)[u]>=2
    ids=3+m
    ids[diag]+=5
    ids[active]=m[active]
    return ids.astype('u1')
def check(args):
    f,d,pos=args
    start=time.monotonic()
    with f.open('rb') as r:
        r.seek(pos)
        raw=r.read(28*BLOCK)
    keys=raw.splitlines()
    checkgrid=decode(raw,d)
    assert len(keys)==len(checkgrid)
    hist=[0,0,0]; worst=Q(1)
    path=HI/f'{f.stem}-{pos//(28*BLOCK):05d}'
    u=np.triu_indices(18,1)
    with gzip.open(str(path)+'.gz','rb') as certs, open(str(path)+'.left','rb') as left:
        for i,key in enumerate(keys):
            a=adj(key)
            m=(a@a)[u]
            slots=slots_for(a,u,m)
            assert np.array_equal(slots,checkgrid[i])
            k=certs.read(1)[0]
            if k==0:
                assert left.readline()==key+b'\n'
                hist[2]+=1
                continue
            assert k in (5,6)
            v,_,_,rank=tables(N,TH,k)
            buf=certs.read(36*sum(rank))
            b=v(buf,slots.tobytes())
            assert b>U0[N]
            hist[k-5]+=1
            worst=min(worst,b-U0[N])
        assert not certs.read(1) and not left.read(1)
    return f.stem,len(keys),hist,worst,time.monotonic()-start
if __name__=='__main__':
    import histsweep
    histsweep.work=check
    histsweep.run(int(sys.argv[1]))
