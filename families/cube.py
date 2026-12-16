"""Look for smaller covers without requiring a single marked exchange on all graphs."""
from exchange import *
import subprocess
M=lookup()
print({i:len(M[i])for i in M})
for k in range(3,6):
 R=[n for n in unique({i:M[i]for i in W},k)if independent(n)]
 print(k,len(R),[edgeset(n) for n in R[:4]])
 if R:
    data=[]
    for n in R:
        EE=edgeset(n)
        F={j:[tuple(x)for x in C['pair_orbits'][j]['entries']]for j in range(37,48)}
        orbs=[next(j for j in F if e in F[j])for e in EE]
        choices={i:[x for x in M[i] if not x&~n]for i in W}
        for z in range(37,48):
            if all(any(set(edgeset(x)).intersection(e for e,o in zip(EE,orbs) if o<=z)for x in choices[i])for i in W):break
        cap=sum(1<<j for j,e in enumerate(E)if e in EE and any(e in F[l]for l in range(37,z+1)))
        C0={i:min((x for x in v if x&cap),key=lambda q:q.bit_count())for i,v in choices.items()}
        data.append((z,max(orbs),sum(orbs),n,C0))
    print("best",sorted(data)[0][:4],edgeset(min(data)[3]))
    codes=[]
    for z,b,t,n,v in sorted(data):
        if z>sorted(data)[0][0]:break
        codes.append(([z,b,t],edgeset(n),{i:dict(omit=edgeset(x),p=M[i][x])for i,x in v.items()}))
    Path("cubes.json").write_text(json.dumps(codes))
    break
