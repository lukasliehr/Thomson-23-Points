"""Lossless coding of integer tensors. No symmetry of competitors is needed."""
from pathlib import Path
import json
from itertools import product
from functools import lru_cache

here=Path(__file__).resolve().parent
def actions():
    pgroup=json.loads((here/'graph.json').read_text())['automorphisms']
    triad=[0,4,7]
    for v in pgroup:
        assert sorted(v)==list(range(23))
        tau=[triad.index(v[i]) for i in triad]
        sign=1 if (tau[1]-tau[0])%3==1 else -1
        yield [3*i+j for i in v for j in tau],sign

@lru_cache(None)
def locations():
    maps=list(actions())
    m=69
    first={}
    rec=[]
    for i in range(-1,m):
        for j in range(m):
            for k in range(j+1):
                key,s=min((((a[i] if i>=0 else -1),max(a[j],a[k]),min(a[j],a[k])),
                           sg if i>=0 else 1) for a,sg in maps)
                q=first.setdefault(key,len(first))
                rec.append((q,s))
    return list(first),rec
