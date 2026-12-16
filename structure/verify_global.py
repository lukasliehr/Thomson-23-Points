"""Three-point lower bound for stationary N=23 with pairwise products <= .816.
No floating-point input. Use the N16 Bernstein kernel at degree 2*K.
"""
from pathlib import Path
from fractions import Fraction
from functools import partial
import sys,json
base=Path(__file__).resolve().parent
ref=base.parent/'references'/'study'/'counts'/'ref'
sys.path.insert(0,str(ref if ref.is_dir() else base/'counts'/'ref'))
from check_cross import eval_cheb, positive, sqrt_outer
import check
from check import X,Y,Z,one,Q,gram,cheb,leg,test_box
if not __debug__: raise RuntimeError('Assertions must be enabled')
N=23
C=1771
B=Q(102,125)
intervals=[(Q(-1),Q(2,5)),(Q(2,5),B)]
def coord(t):return (2*t+1-B)*Q(1)/(1+B)
class Bound:
    def __init__(self,path):
        data=json.loads(Path(path).read_text())
        self.K=K=data['K']
        assert K in (14,15,16) and data['n']==N and data['scale']==49
        unit=2**49
        def frac(v):
            assert isinstance(v,int)
            return Q(v,unit)
        self.c=frac(data['constant'])
        self.force=list(map(frac,data['force']))
        self.zonal=[frac(v)**2 for v in data['zonal']]
        self.F=[gram(f,K+1-i,unit) for i,f in enumerate(data['factors'])]
        assert len(self.force)==K and len(self.F)==K+1 and len(self.zonal)<=2*K
        self.approx=[]
        for i,(lo,hi) in enumerate(intervals):
            a=data['approx'][i]
            h=list(map(frac,a['h']));q=list(map(frac,a['q']))
            ep=frac(a['ep']); er=frac(a['er'])
            assert ep>=0 and er>=0 and 1<=len(h)<=2*K+1 and 1<=len(q)<=2*K
            left=sqrt_outer(2-2*hi,False);right=sqrt_outer(2-2*lo,True)
            w=1-X**2*Q(1,2)
            y=(2*w-hi-lo)*Q(1)/(hi-lo)
            H=eval_cheb(y,h)
            F=eval_cheb(y,q)
            R=1-(1+w)*eval_cheb(coord(w),self.force)
            positive(R-X*(H-ep),left,right)
            positive(1-X**3*(F-er),left,right)
            positive(X**3*(F+er)-1,left,right)
            self.approx.append((h,q,ep,er))
    def kernel(self,u,v,w):
        t,H=u; s,L=v
        A=w-t*s
        D=(1-t*t)*(1-s*s)
        R=[one,A]
        val=0
        for k,M in enumerate(self.F):
            if k>=2:R.append(2*A*R[-1]-D*R[-2])
            val+=R[k]*sum(y*sum(q*x for q,x in zip(row,L)) for y,row in zip(H,M))
        return val
    def polynomial(self,j):
        P=-self.c-Q(N,C)*sum(self.zonal)
        slots=[]; lambdas=[]; inverses=[]
        for i,x in enumerate((X,Y,Z)):
            edge=int(i>=3-j)
            lo,hi=intervals[edge]
            t=lo+(hi-lo)*x
            y=2*x-1
            u=(t,cheb(coord(t),self.K))
            slots.append(u)
            h,q,ep,er=self.approx[edge]
            lambdas.append(eval_cheb(coord(t),self.force))
            inverses.append((eval_cheb(y,q),er))
            potential=eval_cheb(y,h)-ep
            potential-=2*self.kernel(u,u,one)
            potential-=2*sum(v*p for v,p in zip(self.zonal,leg(t,len(self.zonal))[1:]))
            P+=Q(1,N-2)*potential
        for i in range(3):
            h=(i+1)%3
            w=slots[(i+2)%3][0]
            P-=2*self.kernel(slots[i],slots[h],w)
            for x,y in ((i,h),(h,i)):
                q,er=inverses[y]
                P-=(w-slots[i][0]*slots[h][0])*lambdas[x]*q
                P-=sum(map(abs,self.force))*er
        u,v,w=[x[0] for x in slots]
        return P,1+2*u*v*w-u*u-v*v-w*w
    def prove(self,exe,allowance):
        assert allowance>=0
        check.dlim=2*self.K
        check.tensor=partial(check.tensor,degree=2*self.K)
        print('N',N,'K',self.K,'cap',B,'raw',C*self.c,'allowance',allowance,flush=True)
        loss=0
        for j in range(4):
            P,D=self.polynomial(j)
            v,n=test_box([j],P+allowance,D,exe)
            print('boxes',n,'additional per-triple loss',v,flush=True)
            loss=max(loss,v)
        V=C*(self.c-allowance-loss)
        assert V>Q(203860291683,10**9)
        print('Verified energy >=',V)
        print('Strict floor in 1e-9 units',int(V*10**9)-1)
        return V
if __name__=='__main__':
    a=Fraction(sys.argv[3])
    Bound(sys.argv[2]).prove(Path(sys.argv[1]).resolve(),Q(a.numerator,a.denominator))
