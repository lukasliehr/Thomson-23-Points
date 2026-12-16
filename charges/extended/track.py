"""One-time follow-up on external proposal rows. Only graph keys and integer proofs matter."""
from campaign import run,keys
from pathlib import Path
import time,sys
folder=Path(sys.argv[1])
worker=int(sys.argv[2])
seen=set(int(s.split()[0]) for p in Path('.').glob('batchA?.log') for s in p.read_text().splitlines())
rounds=0
while True:
    rows=[]
    for f in sorted(folder.glob('a?.log')):
        rows.extend(s.split() for s in f.read_text().splitlines(keepends=True) if s.endswith('\n'))
    assert len({int(r[0]) for r in rows})==len(rows)
    ids=sorted((int(r[0]) for r in rows if int(r[1])==0 and float(r[2])>=-.007 and int(r[0]) not in seen and int(r[0])%3==worker), key=lambda k:k)
    total=len(rows)
    if ids:
        Path('passB%d_%d.txt'%(worker,rounds)).write_text(''.join(f'{i}\n' for i in ids))
        run(ids,'batchB%d_%d'%(worker,rounds),6)
        seen.update(ids);rounds+=1
    elif total>=5384 or Path('done').is_file():break
    else: time.sleep(4)
