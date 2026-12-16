from pattern import *
from scipy.optimize import linprog
d=Whole(6,3);d.setup(w=.033,q=0)
x=X['vals'];x[-1]=.0053
funcs=[fun(d,k,x) for k in range(11)]
def patterns(free):
  for k,r in enumerate(d.records):
      p=r[1]
      vals=[free.get(q,[]) for q in p]
      for comb in itertools.product(*[range(len(v)+1) for v in vals]):
          if not any(comb):continue
          u=np.array([v[i-1] if i else (-.033,.033) for i,v in zip(comb,vals)])
          yield k,comb,u
def softgrid(lo,hi):
    P=np.array(list(itertools.product([-1.,-.5,0.,.5,1.],repeat=5)))
    return (P+1)*(hi-lo)/2+lo
