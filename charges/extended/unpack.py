"""Attach the signed integer records to their exact original graph keys."""
import lzma,sys,os
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
src=Path(os.environ.get('N23_BASE',here.parents[1]))
keys=(src/'next/queues/order23-through-six.g6').read_bytes().splitlines()
residual=set((here.parent/'open-first.g6').read_bytes().splitlines())
assert len(keys)==len(set(keys))==8746
ids=list(map(int,(here/'indices.txt').read_text().split()))
assert ids==sorted(set(ids)) and min(ids)>=0 and max(ids)<len(keys)
assert all(keys[i] in residual for i in ids)
raw=lzma.decompress((here/'certs.xz').read_bytes())
chunk=4763*4
assert len(raw)==len(ids)*chunk
workers=int(sys.argv[2])
assert 1<=workers<=3
for j in range(workers):
    p=Path(sys.argv[1])/f'job{j}'
    p.with_suffix('.g6').write_bytes(b''.join(keys[i]+b'\n' for i in ids[j::workers]))
    p.with_suffix('.bin').write_bytes(b''.join(raw[t*chunk:(t+1)*chunk] for t in range(j,len(ids),workers)))
print('Attached',len(ids),'records to queue keys')
