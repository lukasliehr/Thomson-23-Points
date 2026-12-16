"""Small rational inequalities for crossing triangles, using the HULL.md inputs."""
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("Enable assertions")
b=Q('.808'); c=Q('.81'); d=Q('.53')
assert 2*c*c-1==Q('.3122')
assert (1-c*c)/(c*c)==Q(3439,6561)
assert (1-b)/(1+b)>Q('.325')**2
assert Q('.193')<2*b*b-1<Q('.498')
# An interior point on a tested arc would make two contacts.
assert b*d-Q('.193')>0 and (b*d-Q('.193'))**2<(1-b*b)*(1-d*d)
t=Q('.498')
r=(1+t)/2
assert r>b*b and t>b+d-1
# Largest h for a positive blocker in HULL.md, section 1.
h2=(b-r)**2/(r-b*b)
assert 2*r/(1+h2)-1>Q('.44565')
assert (1+t-Q('1.168'))**2>(1-t*t)*h2/(1-r)
# Squared norm of a convex combination of x,y and any crossed endpoint
s=Q('1.168'); e=2*b-s
f=1-e*e/(2*(1-d))
assert r>b*b and f>b*b and (r-b*b)*(f-b*b)>(s/2-b*b)**2
print("PASS arc, inclination, empty triangles and hinge lower bound")
