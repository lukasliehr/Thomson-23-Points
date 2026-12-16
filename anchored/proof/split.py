"""Check pair witness with two optional half-interval approximations."""
from general import X,Y,Z,Q,one,positive,sqrt_outer,eval_cheb,TYPES,ROOTS
import general as ck
from itertools import product
import json
from pathlib import Path

class Split(ck.Four):
    def __init__(self,path):
        super().__init__(path)
        data=json.loads(Path(path).read_text())
        d=2**data['scale']
        self.parts={}
        for p in 'XY':
            lo,hi=ck.BOX[p]
            for j in [0,1]:
                part=data['segments'][p][j]
                h,q,ep,er=([Q(y,d) for y in part['h']],[Q(y,d) for y in part['q']],Q(part['ep'],d),Q(part['er'],d))
                assert 0<=ep and 0<=er and len(h)<=25 and len(q)<=24
                w=1-X**2/2
                z=(2*w-hi-lo)/(hi-lo)
                u=2*z+1-2*j
                R=1+(1+w)/2*sum(eval_cheb(z,self.st[p+a]) for a in TYPES[p])
                H=eval_cheb(u,h)
                G=eval_cheb(u,q)
                l=lo+(hi-lo)*j/2
                r=lo+(hi-lo)*(j+1)/2
                L,U=sqrt_outer(2-2*r,False),sqrt_outer(2-2*l,True)
                positive(R-X*(H-ep),L,U)
                positive(1-X**3*(G-er),L,U)
                positive(X**3*(G+er)-1,L,U)
                self.parts[p,j]=(h,q,ep,er)

    def piece(self,t,select):
        P=-self.C[t]
        U=[]
        Gamma=[]
        for x,p,j in zip([X,Y,Z],t,select):
            lo,hi=ck.BOX[p]
            stated=x if p=='D' else (x+j)/2
            u=(lo+(hi-lo)*stated,p,2*stated-1)
            U.append(u)
            P+=self.share(t,u)
            h,q,ep,er=self.U[p] if p=='D' else self.parts[p,j]
            if p!='D' and t==ck.RES[p]:
                old,_,old_ep,_=self.U[p]
                P+=(eval_cheb(2*x-1,h)-ep-eval_cheb(u[2],old)+old_ep)/self.mc[p][t]
            Gamma.append((eval_cheb(2*x-1,q),er))
        for i,a in enumerate(ROOTS[t]):
            j=(i+1)%3
            w=U[(i+2)%3][0]
            P-=2*self.kernel(a,U[i],U[j],w)
            for k,l in [(i,j),(j,i)]:
                x,y=U[k],U[l]
                st=self.st[x[1]+a]
                q,er=Gamma[l]
                P+=(w-x[0]*y[0])*eval_cheb(x[2],st)*q
                P-=sum(map(abs,st))*er
        u,v,w=[u[0] for u in U]
        return P,1+2*u*v*w-u*u-v*v-w*w

    def segment_cost(self,t,executable):
        # The triple sum is invariant under permutations of identical pair types.
        worst=Q(0)
        nodes=0
        for indices in product(*[([0] if p=='D' else [0,1]) for p in t]):
            if any(indices[i]>indices[i+1] and t[i]==t[i+1] for i in range(2)):continue
            val,n=ck.test_box(t,*self.piece(t,indices),executable)
            print(indices,n,val,flush=True)
            worst=max(val,worst)
            nodes+=n
        return worst,nodes
