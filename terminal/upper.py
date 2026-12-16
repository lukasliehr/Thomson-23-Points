"""Additional upper widths for the chamber proof. All subintervals are recomputed by Arb."""
import os,sys,time,lzma,json
from pathlib import Path
src=Path(os.environ.get("N23_BASE",Path(__file__).resolve().parents[1]))
sys.path.insert(0,str(src/'chamber'))
from check import *
caps=[730,742,767,783,777,778]
def high(p,hw):
    return A(hw[p-37])/1000 if p<43 else CAP-center[p]
def domain(h,mask,w,hw):
    _,_,keys=list(records())[h]
    return [(w,high(edge(*e),hw)) if bit else (-w,w) for bit,e in zip(mask,keys)]
def segment(st,h,mask,co,fx,hw,box):
    data,forms,z,c,w,Q0,res=st
    (p,q),(i,j,k,l),keys=list(records())[h]
    colors=[edge(*e) for e in keys]
    ct=[center[v] for v in colors]
    mids=[];rads=[];highs=[high(p0,hw) for p0 in colors]
    for a0,bit in enumerate(mask):
        l0,h0=box[a0]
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
def halves(box,a):
    l,r=box[a]
    m=(l+r)/2
    return box[:a]+[(l,m)]+box[a+1:],box[:a]+[(m,r)]+box[a+1:]
def inspect(proof):
    enabled=proof['enabled']
    hw=proof['widths']
    assert len(hw)==6 and all(type(z)==int and 33<=z<=195 for z in hw)
    assert enabled==sorted(set(enabled)) and all(type(z)==int and 37<=z<=47 for z in enabled)
    assert list(range(41,48))==enabled[-7:]
    assert all(high(k,hw)>A(".033") for k in enabled)
    assert len(proof['entries'])==len({(h,a) for h,a,_ in proof['entries']})
    assert 2<=len(proof["entries"][0][2])<=5
    co={(h,a):row for h,a,row in proof['entries']}
    for f,j,k,v,pw,t in proof['fx']:
        assert all(type(i)==int for i in [f,j,k,v,pw,t])
        assert 0<=f<7 and 0<=j<3 and 0<=k<2 and 0<=v<3 and 0<=pw<=2
    for p in enabled:
        for b in range(len(proof['entries'][0][2])):
            t=0
            for h,(_,_,keys) in enumerate(records()):
                for a,e in enumerate(keys):
                    if edge(*e)==p:
                        v=co[h,a]
                        assert 2<=len(v)==len(proof['entries'][0][2])<=5 and all(type(x)==int for x in v)
                        t+=len(porg[h+37])*v[b]
            assert t==0
    return co,proof['fx'],hw
def verify_upper(path):
    start=time.process_time()
    proof=json.load(lzma.open(path))
    st=state()
    co,fx,hw=inspect(proof)
    enabled=proof['enabled']
    cells=list(patterns(enabled))
    assert len(cells)==len(proof['squares'])
    n=0;worst=1.e6
    for (h,m),blocks in zip(cells,proof['squares']):
        def run(box,tree):
            nonlocal n,worst
            assert type(tree)==list
            if len(tree)==3:
                a,x,y=tree
                assert type(a)==int and 0<=a<5
                left,right=halves(box,a)
                run(left,x);run(right,y)
            else:
                F=segment(st,h,m,co,fx,hw,box)
                value=check_block(F,tree)
                assert value.is_finite()
                assert value>0
                n+=1;worst=min(worst,float(value))
        run(domain(h,m,st[4],hw),blocks)
    closed=[]
    for p in enabled:
        if p>=43 or center[p]+high(p,hw)>A(caps[p-37])/1024:closed.append(p)
    print('PASS additional upper widths',hw,'chamber high patterns',len(cells),'boxes',n,'minimum',worst,'CPU',round(time.process_time()-start,5))
    print('Covered upper orbits under the separate candidate cuts',closed)
    assert closed==list(range(37,48))
    return closed
if __name__=='__main__':verify_upper(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('upper.xz'))
