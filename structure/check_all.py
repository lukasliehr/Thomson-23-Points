"""Recheck the fixed N23 witness list with explicit hypotheses and exact targets."""
from pathlib import Path
import sys
import verify_degree,verify_count,verify_global
from check import Q
if not __debug__: raise RuntimeError('Assertions must be enabled')
bern,bern28=map(lambda x:Path(x).resolve(),sys.argv[1:])
certs=Path(__file__).resolve().parent/'certs'
for d in (2,8):
    val=verify_degree.Valence(certs/f'd{d}53.json')
    assert val.d==d
    val.prove(bern)
for goal in ('H','m','v'):
    print('Testing',goal,flush=True)
    face=verify_count.Face(certs/f'{goal}53.json')
    loss={'H':Q(8,10**6),'m':Q(5,10**6),'v':Q(15,10**7)}[goal]
    p,q,r,s=face.checked(bern,preloss=loss)
    if goal=='H':
        assert q<0 and 4*q+max(0,p*253)+max(0,r*3128)<s
        print('PASS H <= 3')
    elif goal=='m':
        assert p>0 and 49*p+max(-422*q,1855*q)+max(0,r*3128)<s
        print('PASS m >= 50')
    else:
        assert r<0 and 21*r+max(0,p*253)+max(-422*q,1855*q)<s
        print('PASS V <= 20')
g=verify_global.Bound(certs/'global14.json')
assert g.K==14
energy=g.prove(bern28,Q(2,10**7))
assert energy>Q(203860291683,10**9)
print('PASS E > 203.860291683')
