"""Gather successful records, sorted by original queue index."""
from pathlib import Path
import sys,lzma
stats={}
for p in sorted(Path('.').glob('batch[AB]*.log')):
    for line in p.read_text().splitlines():
        r=line.split()
        assert len(r)==9
        i=int(r[0]);assert i not in stats
        stats[i]=(bool(int(r[1])),line)
raw=[];ids=[]
for i in sorted(stats):
    if not stats[i][0]:continue
    b=Path(f'records/{i}.bin').read_bytes()
    assert len(b)==4763*4
    ids.append(i);raw.append(b)
Path('indices.txt').write_text(''.join(f'{i}\n' for i in ids))
Path('unresolved.txt').write_text(''.join(f'{i}\n' for i in sorted(stats) if not stats[i][0]))
Path('search.log').write_text(''.join(stats[i][1]+'\n' for i in sorted(stats)))
Path('certs.xz').write_bytes(lzma.compress(b''.join(raw),preset=5))
print('Selected',len(stats),'checked positive',len(ids),'remaining',len(stats)-len(ids))
if len(sys.argv)>1:
    source=Path(sys.argv[1])
    rows=[s for p in sorted(source.glob('a?.log')) for s in p.read_text().splitlines() if s]
    chosen={int(t[0]):s for s in rows if (t:=s.split())[1]=='0' and float(t[2])>=-.007}
    assert set(chosen)==set(stats),(len(chosen),len(stats))
    Path('eligible.log').write_text(''.join(chosen[i]+'\n' for i in sorted(chosen)))
