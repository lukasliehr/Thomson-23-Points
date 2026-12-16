"""Directed-rounding comparison on the N23 hull candidate."""
from pathlib import Path
import json,lzma,sys
from itertools import combinations as choose
from proofjet import *
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Assertions required')
scale=10**11
root=here.parent
meta=json.loads((root/"candidate/graph.json").read_text())
dom=json.loads((root/"targets/hull-600.json").read_text())
n=23
adj=meta['adjacency']
perms=meta["automorphisms"]
porg=[[tuple(t) for t in o['entries']] for o in meta['pair_orbits']]
pid={e:p for p,orb in enumerate(porg) for e in orb}
def pair(a,b):return tuple(sorted((a,b)))
def edge(a,b):return pid[pair(a,b)]
center=[A(o['t']) for o in meta['pair_orbits']]
rootv=[min(v) for v in meta['vertex_orbits']]
vid={i:p for p,v in enumerate(meta['vertex_orbits']) for i in v}
dof=[(i,j,k) for a,b,c in dom['chart']['faces'] for i,j,k in ((a,b,c),(b,c,a),(c,a,b))]
nxt={(i,j):k for i,j,k in dof}
edges=[e for o in porg[37:] for e in o]
assert sorted(pid)==list(choose(range(23),2)) and len(porg)==48
assert sorted(edges)==sorted((i,j) for i,j in pid if adj[i][j]) and len(edges)==63
assert len(dof)==len(nxt)==126
assert len(perms)==len(set(map(tuple,perms)))==6
assert all([p[i] for i in q] in perms for p in perms for q in perms)
assert sum(map(len,porg))==253
assert all(sum(a==i for a,b,c in dof)==sum(adj[i]) for i in range(n))
assert set(nxt)=={(i,j) for i in range(n) for j in range(n) if adj[i][j]}
for v in perms:
    assert sorted(v)==list(range(n))
    assert all((v[i],v[j],v[k]) in dof for i,j,k in dof)
    assert all(vid[v[i]]==vid[i] for i in range(n))
for o in porg:
    assert sorted(o)==sorted(set(pair(g[o[0][0]],g[o[0][1]]) for g in perms))
def records():
    for p in range(37,48):
        i,j=porg[p][0]
        k,l=nxt[i,j],nxt[j,i]
        yield (p,edge(k,l)),[i,j,k,l],[(i,j),(i,k),(j,k),(i,l),(j,l)]
opp=[p for (_,p),_,_ in records()]
assert len(set(opp))==11 and all(p<37 and len(porg[37+k])==len(porg[p]) for k,p in enumerate(opp))
def pd(K):
    n=len(K)
    for i in range(n):
        diag=K[i][i]
        assert diag>0,('not positive definite',n,i,diag)
        for j in range(i+1,n):
            v=K[j][i]/diag
            for k in range(i+1,j+1):K[j][k]-=v*K[k][i]
def matrix(T,n):
    assert len(T)==n and all(len(r)==n and all(type(v)==int and T[j][i]==v for j,v in enumerate(r)) for i,r in enumerate(T))
    return [[A(v)/scale for v in r] for r in T]
def prep(obj):
    assert all(type(obj[k])==int for k in ("w","c","theta")) and all(type(v)==int for v in obj["lam"])
    B=[matrix(T,5) for T in obj['H']]
    assert len(B)==11
    c,w,theta=map(lambda x:A(x)/scale,(obj['c'],obj['w'],obj['theta']))
    assert theta>=0 and c>0 and w>0
    lam=[A(x)/scale for x in obj['lam']]
    Z=[matrix(T,n) for T in obj['Z']]
    assert len(lam)==5 and len(Z)==6
    for m in Z:pd([r.copy() for r in m])
    z=[[sum(m[i][j] for i,j in o)/len(o) for m in Z] for o in porg]
    lower=-sum(m[i][i] for m in Z for i in range(n))-2*A.pi()*sum(lam[vid[i]] for i in range(n))
    Q=[[zero]*63 for i in range(63)]
    angles={};res=[-2*A.pi() for i in range(23)]
    for i,j,k in dof:
        keys=[pair(j,k),pair(i,j),pair(i,k)]
        s,u,v=[center[pid[e]] for e in keys]
        D=(1-s*s-u*u-v*v+2*s*u*v).sqrt()
        assert D>0
        alpha=((s-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()
        angles[i,pair(j,k)]=alpha
        res[i]+=alpha
    for i in range(n):
        res[i]/=sum(adj[i])
        assert abs(res[i])<A('1e-14')
        grad=[zero]*63
        for a,j,k in dof:
            if a!=i:continue
            keys=[pair(j,k),pair(i,j),pair(i,k)]
            s,u,v=[center[pid[e]] for e in keys]
            D=(1-s*s-u*u-v*v+2*s*u*v).sqrt()
            for e,h in zip(keys,[-1,(v-u*s)/(1-u*u),(u-v*s)/(1-v*v)]):
                grad[edges.index(e)]+=h/D
        for k,r in enumerate(grad):
            for l,s in enumerate(grad):
                Q[k][l]+=2*theta*r*s
    forms=[]
    face_reps=sorted({min(tuple(sorted(v[i] for i in tri)) for v in perms) for tri in dof})
    exps=[e for e in itertools.product(range(4),repeat=3) if sum(e)==3]
    if 'transfer' in obj:
        assert len(face_reps)==7
        assert all(len({tuple(sorted(v[i] for i in tri)) for v in perms})==6 for tri in face_reps)
        ZZZ=obj['transfer']
        assert len(ZZZ)==7 and all(len(r)==2 and all(len(z)==10 and all(type(v)==int for v in z) for z in r) for r in ZZZ)

    for h,((p,q),(i,j,k,l),keys) in enumerate(records()):
        for perm in perms:
            positions=[edges.index(pair(perm[a],perm[b])) for a,b in keys]
            for a,x in enumerate(positions):
                for b,y in enumerate(positions):
                    Q[x][y]+=B[h][a][b]*len(porg[p])/len(perms)
        terms=form(w,[center[edge(a,b)] for a,b in keys],center[q],z[p],z[q],
            [lam[vid[u]] for u in (k,l)],[sum(adj[u]) for u in (k,l)],theta,c,B[h],
            [angles[u,(i,j)] for u in (k,l)],[res[u] for u in (k,l)])
        if 'transfer' in obj:
            for t,ind in [(k,[2,1,0]),(l,[4,3,0])]:
                grp=next(v for v in perms if tuple(sorted((v[i],v[j],v[t]))) in face_reps)
                tri=(grp[i],grp[j],grp[t])
                f=face_reps.index(tuple(sorted(tri)))
                idx0=[tuple(sorted(tri)).index(x) for x in tri]
                corner=idx0[2]
                for h0,powers in enumerate(exps):
                    pow5=[0]*5
                    for a,b in zip(ind,idx0):pow5[a]=powers[b]
                    ind5=idx[tuple(pow5)]
                    ct=sum((int(corner==m)-int(corner==2))*ZZZ[f][m][h0] for m in (0,1))
                    terms.v[ind5]=terms.v.get(ind5,zero)+A(ct)/scale*w*w*w
        forms.append(terms)
    pd(Q)
    return forms,z,lower,c,w

def farbound(H,z,t,c):
    def f(x,prime=False):
        a,b=one,x
        da,db=zero,one
        num=1/(2-2*x).sqrt()
        v=num-c*(x-t)*(x-t)
        dv=num**3-2*c*(x-t)
        for k,r in enumerate(z,1):
            v-=2*r*b;dv-=2*r*db
            a,b=b,((2*k+1)*x*b-k*a)/(k+1)
            da,db=db,((2*k+1)*(x*db+a)-k*da)/(k+1)
        return dv if prime else v
    lo,hi=H
    minv=f(t).upper()
    stack=[(lo,hi,0)]
    eps=A('1e-9')
    while stack:
        l,r,d=stack.pop()
        assert d<40,(t,l,r,minv,floor,derivative)
        mid=(l+r)/2;rad=(r-l)/2
        derivative=f(mid+A(0,rad),True)
        if derivative>0:
            floor=f(l);minv=min(minv,floor.upper())
        elif derivative<0:
            floor=f(r);minv=min(minv,floor.upper())
        else:
            val=f(mid);minv=min(minv,val.upper())
            floor=val-abs(derivative)*rad
        if floor>minv-eps:continue
        stack.extend([(l,mid,d+1),(mid,r,d+1)])
    return minv-eps
def lowpoly(F):
    # For |x|<=1 discard the sign on high monomials, keeping every possible even power.
    rem=[F.v.get(i,zero) for i in range(len(X))]
    for k in range(maxid[6],len(X)):
        if rem[k].is_zero():continue
        y=[2*(x//2) for x in X[k]]
        if sum(y)>6:y[y.index(max(y))]-=2
        rem[idx[tuple(y)]]-=abs(rem[k])
        rem[k]=zero
    for i in sel[1]:rem[i]=zero
    return rem
def check_sos(F,blocks):
    assert len(blocks)==6
    rem=lowpoly(F)
    for h,B in enumerate(blocks,-1):
        m=len(B)
        assert m in (maxid[2],maxid[3]) if h<0 else m in (maxid[1],maxid[2])
        assert all(len(q)==m and all(type(z)==int for z in q) for q in B)
        if h>=0:u=idx[tuple(2*int(h==j) for j in range(5))]
        for i in range(m):
            for j in range(i+1):
                k=pairs[i][j]
                v=A(sum(a*b for a,b in zip(B[i],B[j])))*(1 if i==j else 2)/10**24
                rem[k]-=v
                if h>=0:rem[pairs[k][u]]+=v
    return rem[0]-sum(abs(v) for v in rem[1:])-F.r
def verify(path):
    data=json.load(lzma.open(path))
    forms,z,lower,c,w=prep(data)
    totlinear=[zero]*63
    rows=[[A(int(x)) for x in line.split()] for line in (root/'candidate/reference.txt').read_text().splitlines()]
    P=[[v/sum(a*a for a in row).sqrt()+A(0,'1e-43') for v in row] for row in rows]
    for (i,j),p in pid.items():
        assert abs(sum(u*v for u,v in zip(P[i],P[j]))-center[p])<A('1e-10')
    assert all(t-w>A('.56') and t+w<A('.808') for t in center[37:])
    for p,o in enumerate(porg[:37]):
        if p in opp:continue
        i,j=o[0];m=sum(a*b for a,b in zip(adj[i],adj[j]))
        lo=2*m*A('.56')**2/(1+(m-1)*A('.808'))-1 if m else A(-1)
        hi=A('.338') if m==0 else A('.515') if m==1 else A('.53')
        assert lo<center[p]+A('1e-10') and hi>center[p]-A('1e-10')
        lower+=len(o)*farbound((lo,hi),z[p],center[p],c)
    print('far plus constant',lower,flush=True)
    for h,((p,q),_,keys) in enumerate(records()):
        F=forms[h]
        for perm in perms:
            for a,(i,j) in enumerate(keys):
                b=edges.index(pair(perm[i],perm[j]))
                k=idx[tuple(int(a==l) for l in range(5))]
                totlinear[b]+=F.v[k]*len(porg[p])/len(perms)
        part=check_sos(F,data['squares'][h])
        lower+=len(porg[p])*part
        print('hinge',p,'loss x 1e6',float(1e6*(F.v[0]-part)),'tail x 1e6',float(F.r*1e6),flush=True)
    linear=sum(abs(v) for v in totlinear)
    lower-=linear
    target=A('203.930190663')-c*A('.36999')**2
    print('linear',linear,'bound',lower,'target',target,'margin',lower-target,flush=True)
    assert lower>target
    print('PASS 63-contact halfwidth',w,'penalty',c,flush=True)
if __name__=='__main__':verify(Path(sys.argv[1]) if len(sys.argv)>1 else here/'candidate.xz')
