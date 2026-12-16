"""Small rational inequalities for OPPOSITE.md. Requires HULL.md and STRONG.md."""
from fractions import Fraction as Q
from itertools import product
if not __debug__: raise RuntimeError("Enable assertions")
b=Q('.808'); d=Q('.53'); l=Q('.3122')
t=Q('.52881')
r=(1+t)/2
v=2*r/(1+(b-r)**2/(r-b*b))-1
assert v>Q('.501') and t+v>Q('1.032')
print("PASS t < .52881 by the prior mixed exclusion")
for u,v,t in product([l,b],[l,b],[Q('.460'),d]):
    assert 1-t*t-u*u-v*v+2*t*u*v > Q('.083')
assert Q('.288')**2<Q('.083')
x=Q('.288')/(1+d+2*b)
assert 2*(x-x**3/3)>Q('.18')
assert Q('.851')-Q('.18')<4*Q('.1788')
print("PASS at t >= .460 a third common neighbor forces a degree-four opposite endpoint")
