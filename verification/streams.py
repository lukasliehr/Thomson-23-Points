"""Compare the fresh output streams of a completed parallel.sh run to the published ledger."""
import hashlib,json,lzma,sys
from pathlib import Path
if not __debug__:raise SystemExit('enable assertions')
where=Path(sys.argv[1])
base=where/'bulk'
src=base/'stage3'
work,=src.glob('scanner.????????')
total=0
for band,a,b,n in [('0-6',0,6,64),('7-10',7,10,144),('11-14',11,14,192)]:
    with lzma.open(src/f'ledger/band{a}.xz','rt') as f:published=json.load(f)
    with lzma.open(work/f'ledger/band{a}.xz','rt') as f:fresh=json.load(f)
    assert len(published)==len(fresh)==n
    count=0
    for j,(p,q) in enumerate(zip(published,fresh)):
        path=work/('span'+band)/('z%d'%j)
        for stage in ['left','r','s','low','hi','tail','last']:
            data=path.with_suffix('.'+stage).read_bytes()
            key=stage+'_key'
            assert p[key]==q[key]==[len(data)//45,hashlib.sha256(data).hexdigest()]
            assert len(data)%45==0
            count+=1
        assert data.decode('ascii').splitlines()==p['final']==q['final']
    print('band',band,'parts',n,'matching intermediate and final streams',count,'matching final keys',sum(len(t['final'])for t in published))
    total+=count
for name in ['regular/matched.json','regular/remaining.g6']:
    assert (where/'regular'/name).read_bytes()==(base/name).read_bytes()
assert total==2800
print('PASS',total,'streams and the two regular-graph files')
