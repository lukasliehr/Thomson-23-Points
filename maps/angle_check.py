"""Rigorous check for a labelled angular witness. Requires python-flint and assertions."""
import json,sys,time,itertools
from pathlib import Path
from flint import arb as R,ctx
from obstruction import graph,pd,N
if not __debug__:raise RuntimeError('Assertions required')
ctx.prec=80
scale=10**12
a,b=R(53)/100,R(816)/1000
mid=(a+b)/2;rad=(b-a)/2
def poly(c,x):
    v=c[-1]
    for w in reversed(c[:-1]):v=v*x+w
    return v
def derivative(c):return [i*x for i,x in enumerate(c) if i]
def pairbound(lo,hi,n,z,q,target):
    # Cost and derivative evaluated on a ball. Use the mean value theorem.
    def evalp(t,wantder):
        p,r=R(1),t;dp,dr=R(0),R(1)
        val=R(n)/(2-2*t).sqrt()
        h=val/(2-2*t)
        for l,v in enumerate(z,1):
            val-=2*v*r
            if wantder:
                h-=2*v*dr
                dp,dr=dr,((2*l+1)*(r+t*dr)-l*dp)/(l+1)
            p,r=r,((2*l+1)*t*r-l*p)/(l+1)
        x=(t-mid)/rad
        if wantder:return h-poly(derivative(q),x)/rad
        return val-poly(q,x)
    stack=[(lo,hi,0)];cnt=0
    while stack:
        l,h,d=stack.pop()
        cnt+=1;assert d<27
        c=(l+h)/2;r=(h-l)/2
        g=evalp(c+R(0,r),True)
        if g>0:y=evalp(l,False)
        elif g<0:y=evalp(h,False)
        else:y=evalp(c,False)-abs(g)*r
        if y>target:continue
        stack.extend([(l,c,d+1),(c,h,d+1)])
    return cnt
def facebound(C,L,target,limit=3000000):
    # x in [-1,1]^3, edge products t_i=mid+rad*x_i opposite corner i.
    D=[derivative(w) for w in C]
    def val(x):
        t=[mid+rad*xi for xi in x]
        r=[(1-u*u).sqrt() for u in t]
        y=R(0)
        for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
            y+=poly(C[i],x[i])+L[i]*((t[i]-t[j]*t[k])/(r[j]*r[k])).acos()
        return y
    def grad(x):
        u,v,w=t=[mid+rad*xi for xi in x]
        det=(1-u*u)*(1-v*v)-(w-u*v)**2
        if not det>0:return None
        factor=rad/det.sqrt()
        g=[]
        for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
            u,v,w=t[i],t[j],t[k]
            y=-L[i]*(1+u-v-w)/(1+u)
            y+=((L[j]-L[i])*(w-u*v)+(L[k]-L[i])*(v-u*w))/(1-u*u)
            g.append(poly(D[i],x[i])+factor*y)
        return g
    stack=[([R(0)]*3,[R(1)]*3,0)];cnt=0
    while stack:
        c,r,d=stack.pop()
        cnt+=1
        assert d<72 and cnt<limit,(cnt,d,c)
        g=grad([u+R(0,v) for u,v in zip(c,r)])
        if g is not None:
            err=R(0);ch=False
            for i in range(3):
                if r[i].is_zero():continue
                if g[i]>0 or g[i]<0:
                    c[i]=c[i]-r[i] if g[i]>0 else c[i]+r[i]
                    r[i]=R(0);ch=True
                else:err+=abs(g[i])*r[i]
            y=val(c)
            if y-err>target:continue
            if y<target:raise ArithmeticError((y,target,c))
            if ch:stack.append((c,r,d));continue
        i=max(range(3),key=lambda j:r[j])
        assert r[i]>0
        r[i]/=2
        for sign in (-1,1):
            t=c.copy();t[i]+=sign*r[i]
            stack.append((t,r.copy(),d+1))
    return cnt
def main(path,part='all',pair_err=4,face_err=120):
    start=time.monotonic()
    A=graph(Path('min5.g6').read_text().splitlines()[744])
    g=[6,1,7,14,13,5,0,2,8,15,21,20,12,4,3,9,16,22,18,19,11,10,17]
    h=[4,12,11,3,0,5,13,20,19,10,9,2,1,6,14,21,18,17,16,8,7,15,22]
    group=[list(range(N)),g,h,[g[i] for i in h]]
    assert all([p[i] for i in q] in group for p in group for q in group)
    for p in group:
        assert sorted(p)==group[0] and all({p[j] for j in v}==A[p[i]] for i,v in enumerate(A))
    d=json.loads(Path(path).read_text())
    for name,k in [('verts',1),('orbits',2),('faces',3)]:
        expected=set(t for t in itertools.combinations(range(N),k) if k!=3 or all(i in A[j] for i,j in itertools.combinations(t,2)))
        assert len(expected)=={1:23,2:253,3:42}[k]
        for o in d[name]:
            assert o==sorted([list(t) for t in {tuple(sorted(p[i] for i in o[0])) for p in group}])
            for t in o:expected.remove(tuple(t))
        assert not expected
    Z=d['Z']
    cost=R(0)
    for z in Z:
        assert len(z)==N and all(len(row)==N for row in z)
        assert all(type(u)==int and u==z[j][i] for i,row in enumerate(z) for j,u in enumerate(row))
        pd([row.copy() for row in z])
        cost-=R(sum(z[i][i] for i in range(N)))/scale
    lam=[R(t)/scale for t in d['lam']]
    assert all(type(t)==int for t in d['lam']) and len(lam)==len(d['verts'])
    vid={i:v for v,o in enumerate(d['verts']) for i, in o}
    pid={tuple(pair):p for p,o in enumerate(d['orbits']) for pair in o}
    cost-=2*R.pi()*sum(len(o)*l for l,o in zip(lam,d['verts']))
    assert len(d['beta'])==len(d['faces'])
    rank=len(d['beta'][0][0])
    q=[[R(0)]*rank for _ in d['orbits']];faces=[]
    for f,group0 in enumerate(d['faces']):
        tri=group0[0];L=[len(group0)*lam[vid[i]] for i in tri]
        assert len(d['beta'][f])==3 and all(len(t)==rank and all(type(x)==int for x in t) for t in d['beta'][f])
        C=[[R(x)/scale for x in row] for row in d['beta'][f]]
        for k,i in enumerate(tri):
            p=pid[tuple(j for j in tri if j!=i)]
            q[p]=[x+y for x,y in zip(q[p],C[k])]
        faces.append((C,L))
    floors=d['floors'];k=len(q)
    assert len(floors)==k+len(faces) and all(type(t)==int for t in floors)
    floors=[R(t-100*(pair_err if i<k else face_err))/10**8 for i,t in enumerate(floors)]
    bound=cost+sum(floors)
    print('target',bound,'part',part,flush=True)
    assert bound>R(203930190663)/10**9
    if part in ['all','pairs']:
        count=0
        for p,o in enumerate(d['orbits']):
            i,j=o[0];m=len(A[i]&A[j])
            lo,hi=(a,b) if j in A[i] else ((2*m*a*a/(1+(m-1)*b)-1 if m else R(-1)),a)
            z=[R(sum(y[r][s] for r,s in o))/scale for y in Z]
            count+=pairbound(lo,hi,len(o),z,q[p],floors[p])
        print('pairs OK',count,'nodes',round(time.monotonic()-start,2),flush=True)
    for f,(C,L) in enumerate(faces):
        if part!='all' and str(f) not in part.split(','):continue
        count=facebound(C,L,floors[k+f])
        print('face OK',f,count,'nodes',round(time.monotonic()-start,2),flush=True)
    if part=='all':print('verified energy lower bound',bound,flush=True)
if __name__=='__main__':main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'all',*(map(int,sys.argv[3:])))
