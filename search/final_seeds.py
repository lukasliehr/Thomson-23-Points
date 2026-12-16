"""Reconstruct the numerical inputs to the last two search trees in a fresh search directory."""
from pathlib import Path
import lzma,json,re
import numpy as np
if not __debug__: raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
def read(path):
    head,b=lzma.decompress(path.read_bytes()).split(b'\n',1)
    return json.loads(head),np.frombuffer(b,'u1').reshape(4,-1).T.copy().view('<i4').reshape(-1,4952)
def store(p,data):
    if p.exists():
        if p.read_bytes()!=data:raise ValueError(f'Existing search state differs at {p}')
    else:p.write_bytes(data)
names,seeds=read(here/'seeds/final.xz')
assert len(names)==len(seeds)==len(set(names))==295
warm=dict(zip(names,seeds))
header,records=read(here.parent/'outer/blocks/prefix.xz')
assert header['stem']=='prefix' and header['n']==len(records)==1686
cache=here/'prefix_cache/38'
cache.mkdir(parents=True,exist_ok=True)
roots=here/'roots'
roots.mkdir(exist_ok=True)
def visit(node,t,pos):
    e=-1;m=576
    if type(node)==int:
        assert node in (0,1)
        if node==0:
            s=records[pos];pos+=1
        else:
            assert len(t)==19
            s=warm.pop('n'+t)
        store(cache/f'n{t}.bin',s.tobytes())
    else:
        e,m,left,right=node
        assert type(e)==int and 0<=e<63 and m==576 and len(t)<19
        pos=visit(left,t+'1',pos)
        pos=visit(right,t+'0',pos)
    # The last three fields are unused proposal diagnostics.
    store(cache/f'n{t}.json',json.dumps([node==0,e,m,None,None,None]).encode())
    return pos
assert visit(header['items'],'',0)==len(records)
assert len(warm)==15
for key,row in warm.items():
    assert re.fullmatch('[a-z0-9_-]+',key)
    store(roots/(key+'.bin'),row.tobytes())
print('Restored',len(records),'prefix leaves,',len(names)-len(warm),'continuations and',len(warm),'initial fits.')
