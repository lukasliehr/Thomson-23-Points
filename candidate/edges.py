"""A rigidity test using only 63 tight Gram coordinates."""
from pathlib import Path
from itertools import combinations
import heapq,json,sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'references/study/study'))
from local import A,M,pd,eye,normed,ctx

if not __debug__: raise RuntimeError("Run without -O")
ctx.prec=220
n=23;m=3*n
here=Path(__file__).resolve().parent
adj=json.loads((here/'graph.json').read_text())['adjacency']
pairs=list(combinations(range(n),2))
edges=[(i,j) for i,j in pairs if adj[i][j]]
faces=[(i,j,k) for i,j,k in combinations(range(n),3) if adj[i][j] and adj[i][k] and adj[j][k]]
assert len(edges)==63 and len(faces)==42
rows=[[A(int(v)) for v in r.split()] for r in (here/'reference.txt').read_text().splitlines()]
X=[[v+A(0,'1e-43') for v in row] for row in normed(rows)]
P=M(X)
G=(P*P.transpose()).tolist()
U=M(n,m)
R=M(3,m)
L=M(len(edges),m)
for i in range(n):
    for k in range(3):
        U[i,3*i+k]=X[i][k]
        R[(k+1)%3,3*i+k]=X[i][(k+2)%3]
        R[(k+2)%3,3*i+k]=-X[i][(k+1)%3]
for u,(i,j) in enumerate(edges):
    for k in range(3):
        L[u,3*i+k]=X[j][k]
        L[u,3*j+k]=X[i][k]
J=eye(m)-U.transpose()*U
K=J*L.transpose()*L*J+U.transpose()*U+R.transpose()*R*10
pd(K-eye(m)*A('.58')**2)
costs=eye(23)*(A(1)/4)
for i,j in edges:
    costs[i,j]=costs[j,i]=1
    for a in [i,j]:
        for b in [i,j]:costs[a,b]+=G[i][j]**2/2
for i in range(23):
    Z=K*(A('1.6')**2)
    for j in range(69):
        Z[j,j]-=costs[i,j//3]
    pd(Z)
def cosine_angle(u,v,w):
    return ((w-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()
def metric(w):
    # All unknown contact products are in intervals of halfwidth w around the stationary root.
    B=[[a+A(0,w) for a in row] for row in G]
    known=set()
    todo=[faces[0]]
    def step(i,j,k):
        x,y,z=B[i][j],B[i][k],B[j][k]
        s=(z-x*y)/(1-x*x).sqrt()
        h=(1-y*y-s*s).sqrt()
        assert h>0
        return s,h
    while todo:
        f=todo.pop()
        if f in known:continue
        known.add(f)
        for i,j in combinations(f,2):
            k=sum(f)-i-j
            common=[a for a in range(n) if adj[i][a] and adj[j][a]]
            assert len(common)==2 and k in common
            l=sum(common)-k
            assert not adj[k][l]
            s,h=step(i,j,k)
            t,u=step(i,j,l)
            # If the two incident faces are on the same side, their opposite
            # vertices would have an inner product larger than the assumed cap.
            assert B[i][k]*B[i][l]+s*t+h*u>A('.53') and G[k][l]<A('.53')
            todo.append(tuple(sorted((i,j,l))))
    assert known==set(faces)
    # Dijkstra in the space of oriented edge frames. Costs are rounded up.
    arcs={}
    unit=10**9
    def cost(x):
        return int((abs(x).upper()*unit).ceil().unique_fmpz())+1
    for i,j in pairs:
        if not adj[i][j]:continue
        for a,b in ((i,j),(j,i)):
            ll=[((b,a),cost(B[a][b].acos()-G[a][b].acos()))]
            for k in range(n):
                if adj[a][k] and adj[b][k]:
                    d=cosine_angle(B[a][b],B[a][k],B[b][k])-cosine_angle(G[a][b],G[a][k],G[b][k])
                    u,v,x=B[a][b],B[a][k],B[b][k]
                    corners=[(G[i][j]-w,G[i][j]+w) for i,j in [(a,b),(a,k),(b,k)]]
                    den=min((1+2*i*j*l-i*i-j*j-l*l).lower() for i,j,l in itertools.product(*corners)).sqrt()
                    assert den>0
                    g=w*(1+abs((v-u*x)/(1-u*u))+abs((u-v*x)/(1-v*v)))/den
                    ll.append(((a,k),min(cost(d),cost(g))))
            arcs[a,b]=ll
    total=0
    for i in range(n):
        best={}
        heap=[(0,v) for v in arcs if v[0]==i]
        heapq.heapify(heap)
        while heap:
            d,x=heapq.heappop(heap)
            if x in best:continue
            best[x]=d
            for y,c in arcs[x]:
                if y not in best:heapq.heappush(heap,(d+c,y))
        for j in range(i+1,n):
            err=A(min(d for (a,b),d in best.items() if a==j))/unit
            tilt=min(err.upper(),((1-G[i][j]**2).upper().sqrt()*err+err**2/2).upper())
            if adj[i][j]:tilt=w
            total+=tilt**2
    return A(total)

w=A('.0065')
delta=metric(w)
rho=A('7.58')
assert delta<A('1.305')**2
assert rho-3*delta/(2*rho)>0
assert delta/(rho-3*delta/(2*rho)) < A('.49')**2
for t in (A('.11'),A('.49')):
    assert A('.58')*t*(1-A('1.6')*t) > A(63).sqrt()*w
assert A('.11')**2 < A('.37')**2/A('7.55')
print('PASS 63 edge products within 0.0065, opposite products at most 0.53.')
print('Global Gram distance < 1.305. Aligned displacement < 0.11.')
