from pathlib import Path
import lzma,json,os
C=[json.loads(r) for r in lzma.open(Path(os.environ['N23_BASE'])/'stage3/remaining/charts.jsonl.xz')]
ids=[c['queue_index'] for c in C]
g={c['queue_index']:c['graph6'] for c in C}
def left(i):return not any(Path(f'../{name}/trees/{i}.xz').exists() for name in ['wedge','jet'])
def sym(i):return len(C[ids.index(i)]['chart']['automorphisms'])
Q=sorted(ids,key=lambda i:(-left(i),-sym(i),i))
for i in Q:print(i,g[i])
