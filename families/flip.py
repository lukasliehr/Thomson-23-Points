"""One diagonal change to a surviving 5/6 graph, checked by exact relabeling."""
from chart import *
def adj(E):return [{j for j in range(23) if key(i,j) in E}for i in range(23)]
def match(a,b):
 def sig(A):return [(len(p),sorted(len(A[i])for i in p))for p in A]
 ca,cb=sig(a),sig(b)
 if sorted(ca)!=sorted(cb):return None
 perm=[-1]*23
 def step(remaining,used):
    if not remaining:return list(perm)
    opt={i:[j for j in range(23)if j not in used and ca[i]==cb[j] and all(((i in a[k])==(j in b[l])) for k,l in enumerate(perm) if l>=0)]for i in remaining}
    i=min(remaining,key=lambda j:len(opt[j]))
    for j in opt[i]:
        perm[i]=j
        z=step(remaining-{i},used|{j})
        if z:return z
        perm[i]=-1
    return None
 return step(set(range(23)),set())
def run():
 rows=list(csv.DictReader((here/'open/graphs.csv').open()))
 graphs={int(r['queue_index']):graph(r['graph6']) for r in rows}
 reg={int(r['queue_index']):int(r['min5_index']) for r in rows if r['min5_index']}
 for i in reg:
    assert all(len(q) in (5,6)for q in adj(graphs[i]))
 evidence={}
 for i,v in graphs.items():
    if i in reg:continue
    a=adj(v);choices=[]
    for j,k in sorted(v):
        p,q=sorted(a[j]&a[k])
        alt=v-{(j,k)}|{(p,q)}
        B=adj(alt)
        if any(len(r)not in (5,6)for r in B):continue
        for cid in reg:
            m=match(B,adj(graphs[cid]))
            if m:
                assert sorted(m)==list(range(23)) and {key(m[x],m[y]) for x,y in alt}==graphs[cid]
                choices.append(dict(remove=[j,k],add=[p,q],parent_queue=cid,parent_min5=reg[cid],to_parent=m))
    assert choices,i
    evidence[i]=choices
 data=json.dumps(evidence,separators=(',',':'),sort_keys=True)+'\n'
 p=here/'open/flips.json'
 if '--write' in sys.argv:p.write_text(data)
 assert p.read_text()==data
 print('PASS regular graphs',len(reg),'irregular graphs with a verified one-flip neighbor',len(evidence))
if __name__=='__main__':run()
