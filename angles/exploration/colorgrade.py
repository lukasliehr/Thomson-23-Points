from colorfit import *
from scipy.optimize import minimize
class Rule:
 def __init__(self,path,slack=.00008):
    self.path=path
    if path.startswith('old'):
       self.old=float(path[3:])
       return
    self.old=False
    self.data=json.loads(Path(path).read_text())
    self.degrees=tuple(self.data['degrees'])
    self.pairs=list(combinations_with_replacement(self.degrees,2))
    self.corr=np.column_stack([np.zeros(len(self.data['B'])),np.asarray(self.data['B'])])
    for cost,F in zip(self.data['floors'],combinations_with_replacement(self.degrees,3)):
        for i,k in enumerate(F):
            key=self.pairs.index(tuple(sorted(F[:i]+F[i+1:])))*len(self.degrees)+self.degrees.index(k)
            self.corr[key,0]=(cost-slack)/3
 def co(self,A):
    C=np.zeros((253,7))
    if self.old:
        C[A[triu]>0]=2*self.old*source()[0]
        return C
    e,inc,fr=edge_data(A,self.degrees)
    C[e]=self.corr[inc[e]].sum(1)
    C[e,0]+=offset(A,self.degrees)@self.data["lam"]/63
    return C
def score(A,R,bud=(148,280,370)):
    C=R.co(A);F,ss=proposal(A,C,bud)
    z=np.rint(F*32768)/32768
    gg=np.array([(f.T@f)[triu] for f in np.split(z,np.cumsum(list(RANKS))[:-1])])
    types0=domains(A,types)
    value=-float(U)-np.sum(z*z)
    for k,(lo,hi) in enumerate(types):
        t=np.linspace(float(lo),float(hi),300)
        v=(2-2*t)**-.5-2*gg[:,types0==k].T@np.polynomial.legendre.legvander(t,6)[:,1:].T
        if k==5:v+=C[types0==k]@base(t).T
        value+=np.sum(v.min(1))
    return float(value),ss
if __name__=='__main__':
    family,d,n=sys.argv[1:4];d=int(d)
    if family=='small':g=[A for A in graph(family) if sum(A.sum(1)==4)==d]
    else:g=[A for A in graph(family) if A.sum(1).max()==d and np.all((A@A)[A>0]==2)]
    ids=np.random.default_rng(921).choice(len(g),size=min(int(n),len(g)),replace=False)
    m=np.full(len(ids),-100.)
    for name in sys.argv[4:]:
        r=Rule(name)
        s=np.array([score(g[i],r) for i in ids])
        m=np.maximum(m,s[:,0])
        print(name,len(s),sum(s[:,0]>.00025),sum(m>.00025),np.round(np.percentile(s[:,0],[0,20,50,80,100]),5),np.round(np.percentile(s[:,1]-s[:,0],[0,50,100]),5),flush=True)
