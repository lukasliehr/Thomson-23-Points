from pathlib import Path
import os,json,lzma
base=Path(os.environ['N23_BASE'])
C=json.loads((base/'candidate/graph.json').read_text())
info={r['queue_index']:r for r in map(json.loads,lzma.open(base/'stage3/remaining/charts.jsonl.xz','rt'))}
def emit(file,k,name):
 _,orb,score,s,z,p=json.load(open(file))[k];assert orb==37 and z==[[16,18]]
 q=info[1755]['chart_to_queue']
 ids=[q.index(i) for i in p["1755"]]
 au=next(y for y in C['automorphisms'] if {y[ids[j]] for j in z[0]}=={2,6})
 b=[au[i] for i in ids]
 assert [b[j] for j in [17,19]]==[13,17]
 known={i:[perm[b.index(j)] for j in range(23)] for i,perm in p.items()}
 known['1755']=q
 Path(name).write_text(json.dumps(dict(code=s,boundary=b,embeddings=known),separators=(',',':'),sort_keys=True)+'\n')
 print(name,score,s,b)
emit("hits42.json",0,"disk42.json")
emit("hits32.json",1,"disk32.json")
