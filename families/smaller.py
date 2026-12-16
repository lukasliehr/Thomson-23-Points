"""Find a common disk after selecting uniformly missing diagonals."""
import sys
import subprocess
drop=set(map(int,sys.argv[1:]))
sys.argv=["a","xx"]
from exchange import *
from seven import *
m={int(k):{int(n):x for n,x in v.items()} for k,v in json.loads(Path("known.json").read_text()).items()}
Q={i:m[i] for i in [516,530,564,1754,2437,2458,2493,3821,3822,3823,3824,4059,4060,4061] if i not in drop}
R=[n for n in unique(Q,5)if independent(n)]
def calc(n):
 EE=edgeset(n)
 faces=[v for v in choose(range(23),3)if edges(v)<=set(E)-set(EE)]
 text=' '.join(map(str,[len(faces)]+[v for f in faces for v in f]))
 cnt,dep,tot,mask=map(int,subprocess.check_output(['./diskfast'],input=text.encode()).split())
 print(EE,cnt,dep,tot,flush=True)
 if not cnt:return
 D=[f for j,f in enumerate(faces)if mask>>j&1]
 ec=Counter(e for f in D for e in edges(f))
 border={x for x,c in ec.items() if c==1}
 path=[0]
 while len(path)<23:
    path.append(min(v for v in range(23) if v not in path and key(path[-1],v) in border))
 code=''.join(str(sum(v in f for f in D)) for v in path)
 F=triangulate(code,path);assert {tuple(sorted(v)) for v in F}==set(D)
 assert min(order(F,k)[0]for k in range(21))[:2]==(dep,tot)
 fixed=EE.index((2,6))
 opts={i:{sum(1<<j for j,e in enumerate(EE) if e in edgeset(x)):p for x,p in Q[i].items() if not x&~n} for i in Q}
 for m in range(1,len(EE)):
    take=[p for p in choose([i for i in range(len(EE))if i!=fixed],m)if all(any(u&sum(1<<j for j in p)for u in o) for o in opts.values())]
    if take:break
 if not take:return
 def priority(sub):
    return sorted(next(p for p in F_base if EE[j] in F_base[p]) for j in sub)
 F_base={p:[tuple(x)for x in C["pair_orbits"][p]['entries']]for p in range(37,48)}
 hit=min(take,key=priority)
 req=sum(1<<j for j in hit)
 opt={i:min((u for u in Y if u&req),key=lambda u:(u.bit_count(),u))for i,Y in opts.items()}
 print('hit',hit,[EE[j] for j in hit],opt,flush=True)
 embed={str(i):opts[i][k]for i,k in opt.items()}
 embed['1755']=old[1755]['chart_to_queue']
 return (m,dep,tot),dict(code=code,boundary=path,embeddings=embed,second=sorted(hit))
for j,n in enumerate(sorted(R)):
 d=calc(n)
 if d:
    cost,data=d
    name="five"+str(len(Q))+'-'+str(j)+'.json'
    print(name,cost)
    Path(name).write_text(json.dumps(data,separators=(',',':'),sort_keys=True)+'\n')
