"""Measure the low-degree zonal relaxation on sampled hull cells. No assumption about which edges are weak."""
import sys
from pathlib import Path
import os,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'maps'))
from probe import *
def sample():
    z=Path('raw.g6').read_bytes().splitlines()
    rng=np.random.default_rng(81523)
    i=rng.choice(len(z),size=min(256,len(z)),replace=False)
    Path('pilot.g6').write_bytes(b'\n'.join(z[j] for j in i)+b'\n')
def pilot():
    gs=list(graphs('pilot',8))
    # conservative lower endpoints for positive common counts above four
    types=table_types(.3122,.53,.808,.338,.515)
    ok=[];sc=[];H=collections.defaultdict(list)
    for num,A in gs:
        s,v,buf=test(A,types,(150,240,330))
        n4=sum(A.sum(axis=1)==4)
        exc=sum(np.maximum(A.sum(axis=1)-6,0))
        H[(exc//2)].append(v>0)
        if v>0:ok.append([num,buf.hex()])
        sc.append([num,int(n4),int(exc),float(s),float(v)])
    Path('results.json').write_text(json.dumps(sc))
    Path('verified.json').write_text(json.dumps(ok))
    for k,L in sorted(H.items()):print('excess',2*k,2*k+1,sum(L),'of',len(L))
    print(len(ok),'of',len(gs),'pilot, unbranched broad Delaunay cells')
def replay():
    gs=dict(graphs('pilot',8))
    types=table_types(.3122,.53,.808,.338,.515)
    S=set()
    for i,w in json.loads(Path('verified.json').read_text()):
        assert i not in S
        S.add(i)
        assert verify(types,domains(gs[i],types),bytes.fromhex(w))>U
    print('Replayed',len(S),'of',len(gs))
if __name__=='__main__':
    if len(sys.argv)>1:sample();pilot()
    replay()
