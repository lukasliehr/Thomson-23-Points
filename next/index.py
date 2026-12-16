"""Audit the remaining list. Match degree-five/six records by adjacency, ignoring labeling."""
from pathlib import Path
from collections import Counter
import json
base=Path(__file__).resolve().parent
def adj(g):
 n=ord(g[0])-63
 a=[set() for _ in range(n)]
 for j in range(n):
  for i in range(j):
   k=j*(j-1)//2+i
   if ((ord(g[1+k//6])-63)>>(5-k%6))&1:a[i].add(j);a[j].add(i)
 assert sum(map(len,a))==6*n-12
 return a
def signature(A):
 return sorted((len(v),sorted(len(A[i]) for i in v)) for v in A)
def same(a,b):
 if signature(a)!=signature(b):return False
 n=len(a)
 def dfs(todo,mask,d):
  if not todo:return True
  i=min(todo,key=lambda x:len(d[x]&mask))
  for j in d[i]&mask:
   if dfs(todo-{i},mask-{j},{k:(d[k]&b[j] if i in a[k] else d[k]-b[j]) for k in todo-{i}}):return True
  return False
 return dfs(set(range(n)),set(range(n)),{i:{j for j in range(n) if len(a[i])==len(b[j])} for i in range(n)})
M=[(k,adj(q)) for k,q in enumerate((base.parent/'maps'/'min5.g6').read_text().splitlines()) if max(map(len,adj(q)))==6]
assert len(M)==45
G=(base/'results')
def stats(L,label):
 h=Counter();ids=[]
 for j,g in enumerate(L):
  a=adj(g)
  s=sum(max(0,len(v)-6,5-len(v)) for v in a)
  h[s]+=1
  if s==0:
   k,=[i for i,b in M if same(a,b)];ids.append(k)
 assert len(ids)==len(set(ids)) and 600 in ids
 print(label,len(L),'by defect',sorted(h.items()))
 print('surviving fullerene IDs in min5.g6',sorted(ids))
 return h
L=(G/'hard23.p').read_text().splitlines()+(G/'fifth23.deg').read_text().splitlines()
stats(L,'before splitting')
if (G/'remaining.g6').exists():
 T=(G/'remaining.g6').read_text().splitlines()
 it=iter(L)
 assert all(q in it for q in T)
 stats(T,'after 31 nodes')
for key in ('left00','left01'):
 for row in (G/key).read_text().splitlines():
  graph,ix,mask,diag=row.split();a=adj(graph);m=int(mask); assert len(a)==22
  tri=[[i,j,k] for i in range(22) for j in range(i+1,22) if j in a[i] for k in range(j+1,22) if k in a[i]&a[j] and max(map(len,[a[i],a[j],a[k]]))<=7]
  assert sum(1<<j for j in tri[int(ix)])==m
print('one-insertion masks verified')
