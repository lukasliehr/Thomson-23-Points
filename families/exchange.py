"""Find a small set of independent diagonals for a selected subset of graphs."""
from flip import *
from collections import defaultdict
E=sorted((i,j)for i,j in pairs if C["adjacency"][i][j])
A=adj(set(E))
Z=[tuple(sorted(A[i]&A[j]))for i,j in E]
W={int(s["queue_index"]):graph(s["graph6"])for s in csv.DictReader(open(here/"open/graphs.csv"))}
W.pop(1755)
if sys.argv[1]=="dump":
 for (a,b),(c,d) in zip(E,Z):print(a,b,c,d)
 for i,g in W.items():print(i,*[sum(1<<j for j in q) for q in adj(g)])
 sys.exit()
def lookup():
 out=defaultdict(dict)
 for line in open(sys.argv[2]):
    n=int(line)
    x=set(E)
    for j in range(len(E)):
        if n>>j&1:x.remove(E[j]);x.add(Z[j])
    assert len(x)==63
    for i,g in W.items():
        p=match(adj(x),adj(g))
        if p:
            assert {key(p[a],p[b])for a,b in x}==g
            out[i][n]=p
            break
 return out
def unique(Q,nlim):
 # Minimal covers of the current list can be extended monotonically.
 q={0}
 for i in sorted(Q,key=lambda i:len(Q[i])):
    a={m|p for m in q for p in Q[i] if (m|p).bit_count()<=nlim}
    q=set()
    for x in sorted(a,key=int.bit_count):
        if not any((x&k)==k for k in q):q.add(x)
    if not q:break
 return q
def edgeset(n):return [e for j,e in enumerate(E) if n>>j&1]
def independent(n):
 X=set(edgeset(n))
 for i,y in enumerate(Z):
    if n>>i&1 and any(key(u,v) in X for u in E[i] for v in y):return False
 return True
if __name__=="__main__":
 masks=lookup()
 for i in W:print(i,len(masks[i]),Counter(x.bit_count()for x in masks[i]))
 for exc in [[3997],[3997,692],[3997,692,2170],[3997,692,2170,516]]:
    L={i:masks[i]for i in W if i not in exc}
    for size in range(4,9):
        R=unique(L,size)
        if not R:continue
        L1=[n for n in R if independent(n)]
        print('count',len(L)+1,'edges',size,'covers',len(R),'independent',len(L1),[edgeset(n) for n in sorted(L1)[:2]],flush=True)
        if L1:break
