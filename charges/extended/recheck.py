"""Re-evaluate complete stored numerical records with corrected arctangent polynomial."""
from cert import *
keys=(B0/'next/queues/order23-through-six.g6').read_bytes().splitlines()
j=int(sys.argv[1])
logs=[line for f in sorted(Path('old').glob('batchA?.log')) for line in f.read_text().splitlines()]
with open('batchA%d.log'%j,'w') as log:
    for s in logs[j::3]:
        r=s.split()
        i=int(r[0]);f=Path(f'old/records/{i}.bin')
        if not f.exists():continue
        x=np.fromfile(f,dtype='<i4')
        assert len(x)==4763
        t=time.process_time()
        ok,v=check(keys[i],x)
        Path(f'records/{i}.bin').write_bytes(x.tobytes())
        print(i,ok,r[2],round(v[1],8),round(v[0],10),int(v[2]),int(v[3]),r[7],round(time.process_time()-t,4),file=log,flush=True)
