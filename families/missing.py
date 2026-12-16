from select_code import *
import select_code as S
g={int(i):read(l) for i,l in map(str.split,Path('stage').read_text().splitlines())}
S.g=g
C=json.load(open(src/'candidate/graph.json'))
x=json.load(open(src/'targets/hull-600.json'))['local_to_graph6'];q0=json.load(open(src/'regular/index.json'))['600'][1]
p0=[q0.index(k) for k in x]
A=read(dict((int(i),l)for i,l in map(str.split,Path('stage').read_text().splitlines()))[1755])
assert [[int(y in A[x]) for y in p0] for x in p0]==C['adjacency']
F={n:C["pair_orbits"][n]["entries"] for n in range(37,48)}
def data():
 P=defaultdict(lambda:defaultdict(dict))
 for r in Path('option').read_text().splitlines():
    s,i,*p=r.split();i=int(i)
    p=list(map(int,p));e=bits(g[i],p);P[s][i].setdefault(e,p)
 return P
def live(i):
 return not any(Path(f'../{name}/trees/{i}.xz').exists() for name in ['wedge','jet'])
def rank(P,ids):
 cand=P[1755]
 left={k:P[k] for k in ids if k!=1755}
 val=[]
 for e,w in cand.items():
    missing=[]
    for a,b in decode(e):
      mask=edge(a,b)
      orbit=next(n for n,v in F.items() if sorted([p0.index(w[a]),p0.index(w[b])]) in v)
      q={i for i in left if any(not (mask&t) for t in left[i])}
      if q:missing.append((orbit,q,mask))
    for k in [1,2,3,4,5,6]:
        ok=[]
        for z in choose(missing,k):
            if max(a for a,_,_ in z)>40:continue
            if len(set().union(*(q for _,q,m in z)))==len(left):
                ok.append((k,max(a for a,q,m in z),sum(a for a,q,m in z),sum(m for a,q,m in z),e))
        if ok:val+=ok;break
 return val
def perform(ids):
 options=[]
 for s,P in D.items():
    R=rank(P,ids)
    for k,m,v,mask,e in R:
        options.append((k,m,v,s,mask,e))
 print(len(ids),len(options),Counter(t[0]for t in options),flush=True)
 options.sort();out=[]
 if not options:return
 for k,m,v,s,mask,e in options:
    if k!=options[0][0]:break
    P=D[s]
    r={j:{u:w for u,w in P[j].items() if mask&u!=mask} for j in ids if j!=1755}
    r[1755]={e:P[1755][e]}
    cost,q=best(s,r,24)
    out.append((k,m,cost,s,sorted(decode(mask)),q))
 print('best',min(out)[:5],flush=True)
 Path(f'hits{len(ids)}.json').write_text(json.dumps(sorted(out)[:12],separators=(',',':'))+'\n')
if __name__=='__main__':
 D=data()
 perform(list(g));perform([i for i in g if live(i)])
