"""Scalar bounds on the degree-three star from separation and covering alone."""
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("Enable assertions")
c=Q('.81'); b=Q('.808')
R2=(1-c*c)/(c*c)
p2=(1-b)/(1+b)
assert 0<2*p2<R2
maxp2=(R2-2*p2)**2/R2
assert (1-maxp2)/(1+maxp2)>Q('.68')
cos4=8*(p2/R2)**2-8*p2/R2+1
assert cos4<0
assert b*b+(1-b*b)*cos4<Q('.56')
assert 2*c*c-1==Q('.3122')
print('PASS spoke > .68, rim < .56, all edge products > .3122')
