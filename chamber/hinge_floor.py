"""Last three lower slabs. Assumes the earlier lower cuts in chamber/open-slabs.json.
All tests use rational arithmetic on the original contact graph."""
from pathlib import Path
from fractions import Fraction as Q
import json,itertools
if not __debug__: raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
meta=json.loads((here.parent/'candidate/graph.json').read_text())
slabs=json.loads((here/'open-slabs.json').read_text())
o={tuple(e):k for k,orb in enumerate(meta['pair_orbits']) for e in orb['entries']}
adj=meta['adjacency']
def orbit(i,j):return o[tuple(sorted((i,j)))]
lower={s['orbit']:Q(s['boundary_e9'],10**9) for s in slabs if s['direction']=='<='}
stop={37:Q('.38355'),39:Q('.36235'),40:Q('.36815')}
assert set(lower)==set(range(37,48))
prior=set(lower)-set(stop)
t0,b=Q('.3122'),Q('.808')
def D(s,u,v):return 1-s*s-u*u-v*v+2*s*u*v
def signs(A,B):
    a,d=A;c,f=B
    if a<=0 and c<=0:return a+c<0
    if a>=0 and c<0:return a*a*f<c*c*d
    if c>=0 and a<0:return c*c*d<a*a*f
    return False
for p,t in stop.items():
    i,j=meta['pair_orbits'][p]['pair']
    ns=[k for k in range(23) if adj[i][k] and adj[j][k]]
    assert len(ns)==2
    checks=[];used=[]
    for k in ns:
        l,m=orbit(i,k),orbit(j,k)
        assert l in prior and m in prior
        used+=[l,m]
        u,v=lower[l],lower[m]
        assert u<b and v<b and t0<t
        assert min(D(*x) for x in itertools.product((t0,t),(u,b),(v,b)))>0
        # The partial derivatives in the side products are negative.
        assert b+t-1-min(u,v)<0
        # The derivative in the central product is positive at the two side minima.
        detmin=1-t*t-u*u-v*v+2*t0*u*v
        assert detmin+min((1+r-u-v)*(s-u*v) for r,s in itertools.product((t0,t),repeat=2))>0
        checks.append((1+t-u-v,D(t,u,v)))
    assert signs(*checks)
    print('PASS orbit',p,'pair',i,j,'product >',t,'given lower cuts on',*used)
