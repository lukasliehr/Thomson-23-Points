"""Reconcile the relabelings produced by different plantri recursion splits."""
from census import *
from domain import adj
import numpy as np
from itertools import product
def bijection(g,h):
 a,b=adj(g.encode()),adj(h.encode())
 def color(X):
  d=X.sum(0)
  return [(int(d[i]),*sorted(map(int,d[x.nonzero()[0]]))) for i,x in enumerate(X)]
 ca,cb=color(a),color(b)
 if sorted(ca)!=sorted(cb):return None
 perm=[-1]*23
 def extend(todo,used):
  if not todo:
   assert sorted(perm)==list(range(23)) and np.array_equal(a,b[perm][:,perm])
   return list(perm)
  q={i:[j for j in range(23) if j not in used and ca[i]==cb[j] and all(a[i,k]==b[j,l] for k,l in enumerate(perm) if l>=0)] for i in todo}
  i=min(todo,key=lambda j:len(q[j]))
  for j in q[i]:
   perm[i]=j
   p=extend(todo-{i},used|{j})
   perm[i]=-1
   if p:return p
  return None
 return extend(set(range(23)),set())
def remap():
 q,_=recount(0,6,64,False)
 first=set(Path('../charges/open-first.g6').read_text().splitlines())
 prior=(base/'next/queues/order23-through-six.g6').read_text().splitlines()
 assert len(q)==5391 and len(first)==5384 and first<=set(prior)
 taken=q&first;found={};extra=set()
 for x in sorted(q-first):
    options=[(y,p) for y in sorted(first-q) if (p:=bijection(x,y))]
    if options:
        assert len(options)==1
        g,perm=options[0]
        assert g not in taken
        taken.add(g);found[x]=[prior.index(g),perm]
    else:extra.add(x)
 print('exact',len(q&first),'relabeled by full adjacency',len(found),'extra',len(extra),'not used',len(first-taken),flush=True)
 assert len(taken)+len(extra)==len(q)
 return taken,extra,found
if __name__=='__main__':
 t,e,d=remap()
 Path('proofs/extra.g6').write_text(''.join(x+'\n' for x in sorted(e)))
 Path('proofs/relabel.json').write_text(json.dumps(d,sort_keys=True)+'\n')
