"""Among common disks, minimize the number of varying diagonals while fixing a common flip."""
from missing import *
import select_code as S
import sys
S.g=g
def candidates(data,beam=40):
 opt=[]
 z0=F[37]
 for code,P in data.items():
    if len(P)!=len(g):continue
    for e,w in P[1755].items():
       inv=[w.index(p0[v]) for v in range(N)]
       for x,y in z0:
          vs=[j for j in range(N) if C['adjacency'][x][j]and C['adjacency'][y][j]]
          a,b=inv[x],inv[y];r,t=[inv[h]for h in vs]
          mask=edge(a,b);rev=edge(r,t)
          sides=sum(edge(j,k)for j in (r,t)for k in (a,b))
          assert e&mask and not e&rev and sides&e==sides
          accept={}
          for i,H in P.items():
            if i==1755:continue
            filters={z:p for z,p in H.items() if not z&mask and z&rev and z&sides==sides}
            if not filters:break
            accept[i]=filters
          if len(accept)+1!=len(g):continue
          accept[1755]={e:w}
          cost,q=best(code,accept,beam)
          au=next(y0 for y0 in C['automorphisms'] if {y0[x],y0[y]}=={2,6})
          bnd=[au[p0.index(v)] for v in q[1755]]
          known={i:[perm[bnd.index(j)] for j in range(N)]for i,perm in q.items()};known[1755]=p0
          opt.append((cost,code,bnd,known))
 return opt
if __name__=='__main__':
 print('begin',len(g),flush=True)
 P=data();print('data',len(P),flush=True)
 opts=candidates(P)
 print('options',len(opts))
 res=[]
 for key in [lambda c:c[0],lambda c:(c[0][1],*c[0]),lambda c:(c[0][4],*c[0]),lambda c:(c[0][-2],c[0][-1],*c[0])]:
    score,s,P,A=min(opts,key=key)
    print(score,s,P)
    obj=dict(code=s,boundary=P,embeddings=A)
    Path(f'disk{len(res)}.json').write_text(json.dumps(obj,separators=(',',':'),sort_keys=True)+'\n')
    res.append(obj)
