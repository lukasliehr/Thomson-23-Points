"""Find short common coordinates for the two disjoint quadrilateral patches."""
from pathlib import Path
import os,sys,random
sys.path.insert(0,str(Path(os.environ["N23_BASE"])/"families"))
from flip import *
centers=[(2,6),(11,21)]
G={e for e in pairs if C["adjacency"][e[0]][e[1]]}
A=adj(G);opps=[tuple(sorted(A[i]&A[j]))for i,j in centers]
print('hinges',centers,opps)
kind={}
for mask in range(4):
 e=G.copy()
 for j in range(2):
    if mask>>j&1:e.remove(centers[j]);e.add(opps[j])
 for i in [1755,2458,530]:
    p=match(adj(e),adj(graph(queue[i])))
    if p:
        print(mask,i,p);kind[mask]=i
        break
assert kind=={0:1755,1:2458,2:2458,3:530}
candidate=old[1755]['chart_to_queue']
fixed=G-set(centers)
F=[f for f in choose(range(23),3) if edges(f)<=fixed]
masks=[sum(1<<j for j in f) for f in F]
nb=[[j for j,v in enumerate(masks) if (u&v).bit_count()==2]for u in masks]
assert len(F)==38
def search():
 best=(23,600)
 rnd=random.Random(631)
 for loop in range(500):
    for seed in range(len(F)):
       sel=[seed];seen=masks[seed];h=0;total=0
       front=[seed]
       while h<best[0] and front and len(sel)<21:
          nxt=[j for n in front for j in nb[n] if masks[j]&~seen]
          rnd.shuffle(nxt);front=[];h+=1
          for j in nxt:
             if masks[j]&~seen:
                front.append(j);sel.append(j);seen|=masks[j];total+=h
       if len(sel)==21 and (h,total)<best:
          best=(h,total);faces=[F[j]for j in sel]
          T=Counter(p for f in faces for p in edges(f))
          B={p for p,v in T.items() if v==1}
          boundary=[0]
          while len(boundary)<23:
             boundary.append(min(j for j in range(23) if j not in boundary and key(boundary[-1],j) in B))
          code=''.join(str(sum(int(j in f)for f in faces))for j in boundary)
          print(best,boundary,code,flush=True)
          Path('two-disk.json').write_text(json.dumps(dict(code=code,boundary=boundary),separators=(',',':'))+'\n')
search()
