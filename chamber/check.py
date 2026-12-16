"""Rigorous enlargement of the complete candidate test using signed transfers."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
BASE=HERE.parent
sys.path.insert(0,str(BASE/'endgame'))
from replay import *
import itertools
if not __debug__:raise RuntimeError('Assertions required')
U=A('203.930190663')
CAP=A('.808')
sc=10**12
def stripped(F):
    # Bound high-order monomials by even ones, retaining the affine part.
    rem=lowpoly(F)
    for i in sel[1]:rem[i]=F.v.get(i,zero)
    return rem
def check_block(F,blocks):
    assert len(blocks)==6
    rem=stripped(F)
    for h,B in enumerate(blocks,-1):
        m=len(B)
        assert m in (maxid[2],maxid[3]) if h<0 else m in (maxid[1],maxid[2])
        r=len(B[0])
        assert all(len(q)==r and all(type(z)==int for z in q) for q in B)
        if h>=0:u=idx[tuple(2*int(h==j) for j in range(5))]
        for i in range(m):
            for j in range(i+1):
                k=pairs[i][j]
                v=A(sum(a*b for a,b in zip(B[i],B[j])))*(1 if i==j else 2)/10**24
                rem[k]-=v
                if h>=0:rem[pairs[k][u]]+=v
    return rem[0]-sum(abs(v) for v in rem[1:])-F.r
def angle(s,u,v):
    return ((s-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()
def corner(i,j,k):return angle(center[edge(j,k)],center[edge(i,j)],center[edge(i,k)])
def grad(s,u,v):
    D=(1-s*s-u*u-v*v+2*s*u*v).sqrt()
    return [-1/D,(v-s*u)/((1-u*u)*D),(u-s*v)/((1-v*v)*D)]
def power(t,k):
    z=J(1)
    for _ in range(k):z=z*t
    return z
def poly(C,y):
    v=J(0)
    for c in C[::-1]:v=v*y+A(c)/sc
    return v
def unit_index(a):return idx[tuple(int(a==i) for i in range(5))]
def state():
    data=json.load(lzma.open(BASE/'endgame/candidate.xz'))
    forms,z,lower,c,w=prep(data)
    assert data['w']==3300000000 and data['c']==530000000
    Q0=[check_sos(f,s) for f,s in zip(forms,data['squares'])]
    res=[(sum(corner(a,b,c) for a,b,c in dof if a==i)-2*A.pi())/sum(adj[i]) for i in range(23)]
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
        part=Q0[h]
        lower+=len(porg[p])*part
        print('hinge',p,'loss x 1e6',float(1e6*(F.v[0]-part)),'tail x 1e6',float(F.r*1e6),flush=True)
    linear=sum(abs(v) for v in totlinear)
    lower-=linear*2/w
    target=A('203.930190663')-c*A('.36999')**2
    print('linear',linear,'bound',lower,'target',target,'margin',lower-target,flush=True)
    assert lower>target
    return data,forms,z,c,w,Q0,res
def anchor(st,h,mask,co,fx):
    data,forms,z,c,w,Q0,res=st
    (p,q),(i,j,k,l),keys=list(records())[h]
    colors=[edge(*e) for e in keys]
    ct=[center[v] for v in colors]
    mids=[];rads=[];highs=[A(".066") if p0 in (41,42) else CAP-center[p0] for p0 in colors]
    for a0,high in enumerate(mask):
        l0,h0=(w,highs[a0]) if high else (-w,w)
        assert l0<h0
        mids.append((l0+h0)/2);rads.append((h0-l0)/2)
    sh=[variable(a,r) for a,r in enumerate(rads)]
    d=[x+y for x,y in zip(sh,mids)]
    mid=[x+y for x,y in zip(ct,mids)]
    s,u,v,y,m=[x+t for x,t in zip(sh,mid)]
    D1,d1=tri(s,u,v,*sh[:3]);D2,d2=tri(s,y,m,sh[0],sh[3],sh[4])
    r=(u*y+v*m-s*(u*m+v*y)-D1*D2)*(1-s*s).pow(-1)
    F=leg(s,z[p],ct[0],c)+leg(r,z[q],center[q],c)
    theta=A(data['theta'])/scale
    face_reps=sorted({min(tuple(sorted(v[i] for i in tr)) for v in perms) for tr in dof})
    exps=[e for e in itertools.product(range(4),repeat=3) if sum(e)==3]
    for node,ii,di in [(k,[0,1,2],d1),(l,[0,3,4],d2)]:
        alpha=di+angle(*[mid[a] for a in ii])
        R=alpha-corner(node,i,j)+res[node]
        for a,b in zip(ii,grad(*[ct[a] for a in ii])):R=R-d[a]*b
        F=F+alpha*(A(data['lam'][vid[node]])/scale)-R*R*(theta*sum(adj[node]))
        grp=next(v for v in perms if tuple(sorted((v[i],v[j],v[node]))) in face_reps)
        tr=(grp[i],grp[j],grp[node])
        f=face_reps.index(tuple(sorted(tr)))
        ix=[tuple(sorted(tr)).index(x) for x in tr]
        # Extra transfers conditioned on elevated face edges.
        for f0,jj,k0,v0,pw,amount in fx:
            if f0!=f:continue
            u0=ii[::-1][ix.index(jj)]
            if not mask[u0]:continue
            v=ii[::-1][ix.index(v0)]
            sign=int(k0==ix[2])-int(ix[2]==2)
            X=(d[u0]-w)*(1/(highs[u0]-w))
            F=F-power(X,pw)*d[v]*(sign*A(amount)/sc/w)
        Z=data['transfer'][f]
        for h0,e in enumerate(exps):
            a0=sum((int(ix[2]==j0)-int(ix[2]==2))*Z[j0][h0] for j0 in (0,1))
            prod0=J(A(a0)/scale)
            for a,b in zip(ii[::-1],ix):prod0=prod0*power(d[a],e[b])
            F=F+prod0
    B=matrix(data['H'][h],5)
    for a in range(5):
        for b in range(5):F=F-d[a]*d[b]*(B[a][b]/2)
        F=F-d[a]*(forms[h].v[unit_index(a)]/w)
        if mask[a]:
            Y=(d[a]-w)*(1/(highs[a]-w))
            F=F-poly(co[h,a],Y)
    return F-Q0[h]
def patterns(enabled):
    for h,(_,_,keys) in enumerate(records()):
        valid=[edge(*e) in enabled for e in keys]
        for mask in itertools.product(*[range(1+v) for v in valid]):
            if any(mask):yield h,mask
def verify(path):
    proof=json.load(lzma.open(path))
    st=state()
    enabled=proof['enabled']
    assert enabled==[41,42,43,44,45,46,47]
    co={(h,a):row for h,a,row in proof['entries']}
    fx=proof.get('fx',[])
    assert all(type(p)==int and 37<=p<=47 for p in enabled)
    for f,j,k,v,pw,t in fx:
        assert all(type(i)==int for i in [f,j,k,v,pw,t])
        assert 0<=f<7 and 0<=j<3 and 0<=k<2 and 0<=v<3 and 0<=pw<=2
    for p in enabled:
        assert 37<=p<=47
        for b in range(2):
            t=0
            for h,(_,_,keys) in enumerate(records()):
                for a,e in enumerate(keys):
                    if edge(*e)==p:
                        v=co[h,a]
                        assert len(v)==2 and all(type(x)==int for x in v)
                        t+=len(porg[h+37])*v[b]
            assert t==0
    cells=list(patterns(enabled))
    assert len(cells)==len(proof['squares'])
    for (h,m),blocks in zip(cells,proof['squares']):
        F=anchor(st,h,m,co,fx)
        val=check_block(F,blocks)
        print(h+37,''.join(map(str,m)),'surplus',float(val)*1.e6,flush=True)
        assert val>0
    print('PASS extended upper bounds on orbits',enabled,'cells',len(cells),flush=True)
if __name__=='__main__':verify(HERE/'extension.xz')
