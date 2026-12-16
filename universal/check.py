"""Recheck each scalar degree-count certificate. No numerical optimizer is used."""
import os,sys,json,subprocess,csv,itertools
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'poles'))
from dual import nonnegative,add,scale,legendre
def verify(name):
 obj=json.loads(Path(name).read_text());print(name,flush=True)
 l=obj['leg'];lam=obj['lam'];off=obj['offset'];s=10**12
 m=obj['floor'];r=obj['allowance']
 assert len(obj['hinges'])==1
 H=obj['hinges'][0];assert all(len(p)==3 for p in H)
 assert len(lam)==len(off) and 1<=len(lam)<=5
 params=[len(l),len(lam),len(H),r,*l,*lam,*off,*itertools.chain(*H)]
 assert all(type(v)==int and abs(v)<2**49 for v in [m]+params)
 assert all(v>=0 for v in l)
 p=[Q(-m,s)]
 for c,L in zip(l,legendre(len(l))):p=add(p,scale(L,Q(-c,s)))
 print('nonedge panels',nonnegative(p,Q(-1),Q(5264,10000)),flush=True)
 subprocess.run(['./face'],input=(" ".join(map(str,params))+"\n").encode(),check=True)
 # enclosure of pi by Machin's identity
 def arctan(k):return sum(Q((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(25))
 pi=16*arctan(5)-4*arctan(239); assert 16*Q(1,5**51)+4*Q(1,239**51)<Q(1,10**33)
 q=[max((Q(d*b)-2*a*pi-2*abs(a)*Q(1,10**33))/s for a,b in zip(lam,off)) for d in range(4,9)]
 const=Q(190*m-42*r,s)-Q(23*sum(l),2*s)
 a,b,c,d,e=q
 slope=min(a-2*b+c,b+d-2*c)
 intercept=const+12*b+11*c-Q(203930190663,10**9)
 eight=e+2*b-3*c-2*slope
 row=tuple(int(z*10**6//1) for z in [intercept,slope,eight])
 print("affine lower estimate of excess (millionths)",*row,flush=True)
 return const,q,row
if __name__=='__main__':
 rules=[verify(x) for x in sys.argv[1:]]
 u=Q(203930190663,10**9)
 assert len(rules)==3
 caps=(14,13,11,6)
 for i in range(24):
    b=max(2*i,caps[i]+1) if i<4 else 2*i
    assert all(v>=0 for _,_,(_,v,w) in rules)
    assert max(a+v*b+w*i for _,_,(a,v,w) in rules)>0
 cases={}
 for a,b,c in itertools.product(range(24),repeat=3):
    d=12-2*a+b+2*c;e=23-a-b-c-d
    if min(d,e)<0:continue
    scores=[f+sum(i*j for i,j in zip([a,d,e,b,c],q)) for f,q,row in rules]
    cases[a,b,c]=max(scores)-u
    if c>=4 or a+b+2*c>caps[c]:assert cases[a,b,c]>0
 print('largest possible b by number of vertices of degree eight')
 for c in sorted({i[2] for i,v in cases.items() if v<=0}):
    print(c,max(i+j+2*k for (i,j,k),v in cases.items() if k==c and v<=0))
 rare={}
 with (base/'census/degrees.csv').open() as f:
    for row in list(csv.reader(f))[1:]:
       n,a,b,c,k=map(int,row)
       if n==23 and cases[a,b,c]<=0:rare[a,b,c]=k
 lines=['n4,n7,n8,count']+[f'{a},{b},{c},{k}' for (a,b,c),k in sorted(rare.items())]
 Path('uncovered.csv').write_text('\n'.join(lines)+'\n')
 assert sum(rare.values())==171946087
 print('smallest certified excess, truncated to 1e-12',min(int(v*10**12) for v in cases.values() if v>0))
 print('outstanding before graph filter',sum(rare.values()),'removed',748415022-sum(rare.values()),flush=True)
