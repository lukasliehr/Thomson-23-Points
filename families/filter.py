"""Small interval filter for a box in the common 43-product chart.

JSON input is a list of exactly 43 integer [lower,upper] pairs scaled by 10^9.
Optional second argument selects a task by orbit number and restricts to the
canonical order of that test. An empty answer rules out the selected domain
in the box, assuming the structural inputs. Passing is inconclusive.
"""
from pathlib import Path
import lzma,json,sys,itertools
from flint import arb as R,ctx
if not __debug__:raise SystemExit('enable assertions')
ctx.prec=120
p=Path(__file__).resolve().parent
def read(n):return json.loads(lzma.decompress((p/'open'/n).read_bytes()))
D=read('common.json.xz')
near=read('near.json.xz')
second=json.loads((p/'open/second.json').read_text())
extra={r['mask']:r for r in read('subregions.json.xz')['partial']}
pairs=list(itertools.combinations(range(23),2))
near_caps=[[i,j,min(z[0]for z in q),max(z[1]for z in q)]for (i,j),q in zip(pairs,zip(*(m['pair_bounds_e9']for m in near)))]
def key(i,j):return (min(i,j),max(i,j))
def rangeof(a,b,k=10**9):
 assert type(a)==type(b)==int and a<=b
 return (R(a)/k).union(R(b)/k)
class Empty(Exception):pass
def meet(a,b):
 if not a.overlaps(b):raise Empty
 return a.intersection(b)
lo=R(3122)/10000;hi=R(808)/1000
one=R(1);unit=rangeof(-1,1,1);rad=rangeof(26,1000,1000)
K=R(13122)/3439
assert K*(1-hi)**3>R(26)/1000
def cross(a,b):return [a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3]for j in range(3)]
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def sub(a,b):return [x-y for x,y in zip(a,b)]
def triple(a,b,c):return dot(a,cross(b,c))
def h(s,u,v):
 d=1-s*s-u*u-v*v+2*s*u*v
 if d<K*(1-s)*(1-u)*(1-v):raise Empty
 return meet(d,rad).sqrt()
def recover(box,close=False):
 assert len(box)==len(D['inputs'])==43
 t={tuple(x):meet(rangeof(*y),rangeof(3122,8080,10000)) for x,y in zip(D['inputs'],box)}
 i,j,k=D['seed'];s=t[key(i,j)]
 X={i:[one,R(0),R(0)],j:[s,(1-s*s).sqrt(),R(0)]}
 for i,j,k in [D['seed']]+D['additions']:
    assert i in X and j in X and k not in X
    s,u,v=t[key(i,j)],t[key(i,k)],t[key(j,k)]
    c=h(s,u,v);w=cross(X[i],X[j])
    X[k]=[meet(((u-s*v)*a+(v-s*u)*b+c*f)/(1-s*s),unit) for a,b,f in zip(X[i],X[j],w)]
    if not dot(X[k],X[k]).contains(1):raise Empty
 for i,j,a,b in (near_caps if close else D['all_pair_bounds_e9']):
    y=meet(dot(X[i],X[j]),rangeof(a,b))
    t[i,j]=meet(y,t[i,j]) if (i,j) in t else y
 for i in range(23):t[i,i]=one
 for f in D['disk']:
    i,j,k=f
    if triple(X[i],X[j],X[k])<=0:raise Empty
 return X,t
def signs(X,patches=None):
 must=absent=0
 for n,q in enumerate(D['quadrilaterals'] if patches is None else patches):
    a,b,c,d=[X[k]for k in q['rim']]
    det=triple(sub(b,a),sub(c,a),sub(d,a))
    if det>0:must|=1<<n
    if det<0:absent|=1<<n
 return must,absent
def checkmask(X,t,m,rule=None,cylinders=None):
 t=t.copy()
 for e,ab in zip(pairs,m['pair_bounds_e9']):t[e]=meet(t[e],rangeof(*ab))
 if rule:
    win=tuple(rule['pair'])
    images=[tuple(z)for z in rule['representative_at_most'][str(m['mask'])]]
    for z in images:
       if t[win]>t[z]:raise Empty
       t[z]=meet(t[z],t[win].union(one))
       t[win]=meet(t[win],t[z].union(-one))
 if m['mask']:
    a,b=m['minimum_cap']
    if all(t[i,j]>=R(a)/b for i,j,*_ in m['hinges']):raise Empty
    table=second[str(m['queue_index'])]['near' if 'to_main' in m else 'main']
    assert [z[:2]for z in table]==[z[:2]for z in m['hinges']]
    # If two intervals may lie below 542/1024 the second condition cannot yet
    # reject them. If just one can, apply that edge's own secondary cap.
    possible=[(i,j,mx) for i,j,mx in table if not (t[i,j]>=R(542)/1024)]
    if not possible:raise Empty
    if len(possible)==1:
       i,j,mx=possible[0]
       if all(t[k,l]>=R(mx)/1024 for k,l,_ in table if (i,j)!=(k,l)):raise Empty
 if m['mask'] in extra:
    q=extra[m['mask']]
    P=m.get('to_main',list(range(23)))
    yes=no=0
    for j,e in enumerate(q['edges']):
        x=t[key(P.index(e[0]),P.index(e[1]))]
        if x>R(9)/16:no|=1<<j
        if x<R(9)/16:yes|=1<<j
    available=q['open'] if cylinders is None else [q['open'][n] for n in cylinders]
    if all((int(a,16)&no)or (int(b,16)&yes) for a,b in available):raise Empty
 angles=[R(0) for _ in X];nc=2*R.pi()
 for i,j,k,l in m['hinges']:
    s=t[i,j];u=t[key(i,k)];v=t[key(j,k)]
    a=t[key(i,l)];b=t[key(j,l)]
    g=h(s,u,v);q=h(s,a,b)
    if (1+s-u-v)/g+(1+s-a-b)/q<0:raise Empty
    r=key(k,l)
    t[r]=meet(t[r],(u*a+v*b-s*(u*b+v*a)-g*q)/(1-s*s))
    if triple(X[i],X[j],X[k])<=0 or triple(X[j],X[i],X[l])<=0:raise Empty
    angles[k]+=R.pi()/2-((s-u*v)/g).atan()
    angles[l]+=R.pi()/2-((s-a*b)/q).atan()
 if not all(z.overlaps(nc) for z in angles):raise Empty
 E=R(0);force=[[R(0) for _ in range(3)] for i in X]
 for i,j in pairs:
    s=t[i,j];a=1/(2-2*s).sqrt();E+=a
    for r in range(3):
       force[i][r]+=a**3*(X[j][r]-s*X[i][r])
       force[j][r]+=a**3*(X[i][r]-s*X[j][r])
 if E>R(203930190663)/10**9:raise Empty
 if not all(z.contains(0) for r in force for z in r):raise Empty
 return E
def test(box,orbit=None):
 ans={}
 try:
    X,t=recover(box)
    must,absent=signs(X)
    if orbit is not None:
        row,=[r for r in D['comparisons'] if r['orbit']==orbit]
        p0=tuple(row['pair'])
        t[p0]=meet(t[p0],rangeof(-1000000000,row['upper_e9']))
        for i,j,z in row['zero_mask_prior_floors']:
            t[i,j]=meet(t[i,j],rangeof(z,808000000))
 except Empty:return ans
 for m in D['cases']:
    k=m['mask']
    if must&~k or absent&k:continue
    if orbit is not None and k not in row['allowed_masks']:continue
    try:ans[k]=checkmask(X,t,m,row if orbit is not None else None)
    except Empty:continue
 return ans
def alternate(box,by_orbit=False):
 # These labels are different from those used for the ordered main tests.
 # Only alternatives are tested. Do not impose prior candidate thresholds.
 ans={}
 chosen={z['mask']:z['kept_indices']for z in json.loads((p/'open/quotient.json').read_text())} if by_orbit else None
 try:X,t=recover(box,True)
 except Empty:return ans
 for m in near:
    if not m['omitted']:continue
    r=dict(pair=m['omitted'][0],representative_at_most={str(m['mask']):m['minimal_images']})
    try:
       if by_orbit:ans[m['mask']]=checkmask(X,t,m,None,chosen[m['mask']])
       else:ans[m['mask']]=checkmask(X,t,m,r)
    except Empty:continue
 return ans
def three_patches(box,orbit):
 # Use only the short labeling and the indicated comparison from three.json.
 spec=json.loads((p/'open/three.json').read_text())
 row,=[r for r in spec['comparisons'] if r['orbit']==orbit]
 ans={}
 try:X,t=recover(box,True)
 except Empty:return ans
 must,absent=signs(X,spec['quadrilaterals'])
 for case in row['cases']:
    code=case['code']
    if must&~code or absent&code:continue
    m,=[z for z in near if z['queue_index']==case['queue_index']]
    u=t.copy()
    try:
       e=tuple(row['pair'])
       u[e]=meet(u[e],rangeof(-1000000000,case['upper_e9']))
       for i,j,z in case['floors']:u[i,j]=meet(u[i,j],rangeof(z,808000000))
       r=dict(pair=row['pair'],representative_at_most={str(m['mask']):case['minimum_among']})
       ans[code]=checkmask(X,u,m,r)
    except Empty:continue
 return ans
def selftest():
 box=[[312200000,808000000]for e in D['inputs']]
 assert set(test(box))=={m['mask'] for m in D['cases']}
 print("PASS unreduced input box admits every remaining mask")
 for row in D['comparisons']:
    assert set(test(box,row['orbit']))==set(row['allowed_masks'])
    assert set(map(int,row['representative_at_most']))==set(row['allowed_masks'])
    assert len(row['representative_at_most']['0'])==6
 print("PASS both ordered tests retain exactly the expected masks at the root")
 assert set(alternate(box))=={m['mask'] for m in D['cases'] if m['mask']}
 assert set(alternate(box,True))=={m['mask'] for m in D['cases'] if m['mask']}
 print("PASS the second labeling admits all alternatives")
 assert set(three_patches(box,37))=={0,1} and set(three_patches(box,38))=={0,2,6}
 print("PASS the short comparison covers codes 0 and 1, then 0, 2 and 6")
 tab=(p.parent/'candidate/reference.txt').read_text().splitlines()
 vec=[list(map(R,r.split())) for r in tab]
 X=[[t/dot(x,x).sqrt()for t in x]for x in vec]
 ref=[]
 for i,j in D['inputs']:
    t=10**9*dot(X[i],X[j])
    a=int(float(t.mid()));assert abs(t-a)<2
    ref.append([a-5,a+5])
 out=test(ref)
 assert set(out)=={0} and out[0].contains(R('203.93019066287853616'))
 print("PASS small reference box retains only the candidate",out[0])
 for r in D['comparisons']:assert not test(ref,r['orbit'])
 assert not alternate(ref)
 assert not alternate(ref,True)
 assert not three_patches(ref,37) and not three_patches(ref,38)
 print('PASS reference box disjoint from remaining comparisons')
 bad=[[312200000,312210000]for e in D['inputs']]
 assert not test(bad)
 print("PASS impossible input near lower endpoints excluded")
if __name__=='__main__':
 if len(sys.argv)==1:selftest()
 else:
    data=json.loads(Path(sys.argv[1]).read_text())
    arg=sys.argv[2] if len(sys.argv)>2 else None
    if arg in ('near37','near38'):
       print("open three-patch codes",sorted(three_patches(data,int(arg[-2:]))))
    else:
       ans=alternate(data,arg=='quotient') if arg in ('near','quotient') else test(data,int(arg) if arg else None)
       print("open masks",sorted(ans))
