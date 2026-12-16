"""Upper bounds on the second smallest edge product of all remaining alternatives."""
from check import *
from unfinished import adj
import itertools
def domains(t,g):
 assert type(t)==list
 if len(t)==4:
    e,n,left,right=t
    assert type(e)==type(n)==int and 0<=e<63 and g[e,0]<n<g[e,1]
    a,b=g.copy(),g.copy();a[e,1]=n;b[e,0]=n
    yield from domains(left,a);yield from domains(right,b)
 else:
    assert len(t)==4952 and all(type(z)==int and abs(z)<2**31 for z in t)
    yield g,np.array(t,dtype='<i4')
def prepare(path,cutoff):
 src=Path(__file__).resolve().parents[1]
 keys=(src/'families/open/graphs.g6').read_bytes().splitlines()
 assert len(keys)==4 and set(keys)=={graphs[j]for j in (1755,530,2458,3822)}
 data={r['queue_index']:r for r in map(json.loads,lzma.open(base/'stage3/remaining/charts.jsonl.xz','rt'))}
 groups={}
 for i in [530,2458,3822]:
    E=adj(graphs[i])
    assert len(E)==63 and data[i]['graph6'].encode()==graphs[i]
    assert data[i]['chart_to_queue']==list(range(23))
    group=set()
    for p in data[i]['chart']['automorphisms']:
       assert sorted(p)==list(range(23))
       q=tuple(E.index(tuple(sorted((p[a],p[b]))))for a,b in E)
       assert sorted(q)==list(range(63))
       group.add(q)
    assert tuple(range(63)) in group and all(tuple(h[j] for j in g) in group for g in group for h in group)
    groups[i]=group
 seen={i:{}for i in groups}
 tasks=[];count=Counter();edges=Counter()
 blob=path.read_bytes()
 for row in json.loads(lzma.decompress(blob)):
    if len(row)==3:i,e,t=row;bound=cutoff
    else:i,e,bound,t=row
    assert type(i)==type(e)==type(bound)==int and i in groups and 0<=e<63 and 542<=bound<=cutoff
    images={g[e]for g in groups[i]};assert e==min(images)
    for f in images:
       assert f not in seen[i];seen[i][f]=bound
    domain=intervals();domain[:,0]=bound;domain[e]=[319,542]
    for g,w in domains(t,domain):
        tasks.append((i,count[i],graphs[i],g,w))
        count[i]+=1
    edges[i]+=1
 for i in groups:assert sorted(seen[i])==list(range(63))
 print('archive',hashlib.sha256(blob).hexdigest(),'representatives',sum(edges.values()),'leaves',len(tasks),flush=True)
 for i in groups:print('graph',i,'representatives',edges[i],'leaves',count[i],'strict second bounds /1024',sorted(Counter(seen[i].values()).items()),flush=True)
 return tasks,seen
def run(path,cutoff,write):
 tasks,seen=prepare(path,cutoff)
 with mp.Pool(int(os.getenv('JOBS',4)),initializer=init)as pool:
    results=list(pool.imap_unordered(one,tasks,chunksize=1))
 assert len(results)==len(tasks) and min(z[2]for z in results)>0
 print('PASS second smallest',max(max(x.values())for x in seen.values()),'/1024, minimum excess',min(z[2]for z in results),'boxes',sum(z[3]+z[4]for z in results),'fallback count',sum(z[6]for z in results),'CPU',sum(z[5]for z in results),flush=True)
 if write:
    d=Path(__file__).resolve().parents[1]/'families/open'
    near=json.load(lzma.open(d/'near.json.xz'));main=json.load(lzma.open(d/'common.json.xz'))['cases']
    out={}
    for i,edges in seen.items():
        labels={}
        for name,cases in [('near',near),('main',main)]:
           r=next(m for m in cases if m['queue_index']==i)
           E=adj(graphs[i]);p=r['label_to_queue']
           assert sorted(p)==list(range(23))
           labels[name]=[[a,b,edges[E.index(tuple(sorted((p[a],p[b]))))]]for a,b,k,l in r['hinges']]
           assert len(labels[name])==63
        out[i]=labels
    q=d/'second.json';s=json.dumps(out,separators=(',',':'),sort_keys=True)+'\n'
    if write=='--write':q.write_text(s)
    assert q.read_text()==s
if __name__=="__main__":run(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else None)
