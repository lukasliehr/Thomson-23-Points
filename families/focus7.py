"""Generate the permutations. The independent proof is chart.py with quads.py."""
import sys
sys.argv=["a","xx"]
from exchange import *
from seven import *
m={int(k):{int(n):x for n,x in v.items()} for k,v in json.loads(Path("known.json").read_text()).items()}
Q={i:m[i] for i in [516,530,564,1754,2170,2437,2458,2493,3821,3822,3823,3824,4059,4060,4061]}
EE=[(0,17),(2,6),(3,19),(4,13),(5,7),(9,18),(14,21)]
n=sum(1<<E.index(e) for e in EE)
assert independent(n)
ans=json.loads(Path('seven2.json').read_text())
selected={'1755':old[1755]['chart_to_queue']}
for i,h in Q.items():
    opt={sum(1<<j for j,e in enumerate(EE) if e in edgeset(x)):p for x,p in h.items() if not x&~n}
    code=min((u for u in opt if (u&65) and (u&2)),key=lambda u:(-int(bool(u&64)),-int(bool(u&1)),u.bit_count(),u))
    selected[str(i)]=opt[code]
    print(i,code)
ans['embeddings']=selected
Path('compact7.json').write_text(json.dumps(ans,separators=(',',':'),sort_keys=True)+'\n')
