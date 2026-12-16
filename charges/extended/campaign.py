"""Generate signed-integer certificates for a supplied list of original queue indices."""
from cert import *
keys=(B0/'next/queues/order23-through-six.g6').read_bytes().splitlines()
def run(indices,target,steps):
    t0=time.process_time()
    with Path(target+'.log').open('w') as fout:
        for i in indices:
            t=time.process_time()
            raw,d=fit(keys[i],None,steps,show=False)
            t1=time.process_time()
            line,x=cert(dict(x=d,line=keys[i]),n=35)
            assert len(x)==4763 and line==keys[i]
            ok,v=check(line,x)
            Path('records/'+str(i)+'.bin').write_bytes(x.tobytes())
            print(i,ok,round(raw,8),round(v[1],8),round(v[0],10),int(v[2]),int(v[3]),round(t1-t,4),round(time.process_time()-t1,4),file=fout,flush=True)
    print(target,len(indices),round(time.process_time()-t0,3))
if __name__=='__main__':
    file,j,n,steps,target=sys.argv[1:]
    ix=list(map(int,Path(file).read_text().split()))
    assert len(set(ix))==len(ix)
    run(ix[int(j)::int(n)],target,int(steps))
