"""Expand byte-plane integer records keyed to the exact original order. Check that the open queue is the complementary set."""
import sys,lzma,json,os
from pathlib import Path
import numpy as np
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
old=base/'next/queues'
p=Path('proofs')
L=(old/'order23-through-six.g6').read_bytes().splitlines()
extra=(old/'order23-sampled-above-six.g6').read_bytes().splitlines()
assert len(L)==8746 and len(extra)==4
B=L+extra
ids={g:i for i,g in enumerate(B)}
assert len(B)==len(ids)
first=[ids[g] for g in Path('../charges/open-first.g6').read_bytes().splitlines()]
assert len(first)==5384 and first==sorted(set(first)) and max(first)<8746
todo=set(first)|set(range(len(L),len(B)))
def write(stem,keys,count,n,path):
 ind=list(map(int,(p/(stem+'.ids')).read_text().split()))
 assert ind==sorted(set(ind)) and 0<=min(ind)<=max(ind)<len(keys)
 data=lzma.decompress((p/(stem+'.xz')).read_bytes())
 assert len(data)==len(ind)*count*4
 values=np.frombuffer(data,'u1').reshape(4,len(ind),count).transpose(1,2,0).copy()
 for j in range(min(n,len(ind))):
  name=path/f'{stem}.{j}'
  Path(str(name)+'.g6').write_bytes(b''.join(keys[k]+b'\n' for k in ind[j::n]))
  Path(str(name)+'.bin').write_bytes(values[j::n].tobytes())
 print(stem,len(ind),'proofs',flush=True)
 return set(ind)
if __name__=='__main__':
 path,n,mode=Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
 assert 1<=n<=128
 if mode=='base':
  for tag,k in [('plain',4133),('opp',4322)]:
   done=write(tag,B,k,n,path)
   assert done<=todo;todo-=done
  assert max(todo)<len(L)
  for tag,done in [('odd',set(map(int,Path('../charges/extended/indices.txt').read_text().split()))),('regular',{v for v,q in json.loads(Path('../regular/matched.json').read_text()).values()})]:
   assert done<=set(range(len(L)))
   print(tag,len(done),'new exclusions',len(todo&done),flush=True);todo-=done
  assert [B[i] for i in sorted(todo)]==(p/'open-base.g6').read_bytes().splitlines()
  assert sorted(todo)==[int(r.split()[0]) for r in (p/'ids-base.txt').read_text().splitlines()]
  print('Verified complement',len(todo),flush=True)
 else:
  assert mode=='broad'
  t=(p/'broad.g6').read_bytes().splitlines()
  assert t and len(t)==len(set(t))
  done=write('broad',t,4133,n,path)
  assert (p/'open-broad.g6').read_bytes().splitlines()==[g for i,g in enumerate(t) if i not in done]
