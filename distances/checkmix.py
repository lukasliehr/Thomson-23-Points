"""Crossing check with a stronger sum in the separate sigma term."""
import json,sys
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'anchored'/'proof'))
from verify import ck,Q,check
if not __debug__:raise RuntimeError('Assertions required')
path=base/'mixed10_5260.json'
data=json.loads(path.read_text())
assert data['geometry'][:3]==[23,4980,8080] and data['a2']==5260
sigma=Q(data['sigma'],2**data['scale'])
extra=Q(152,100000)
bound=Q(1024,1000)+extra
class Extra(ck.Four):
    def share(self,t,u):
        p=super().share(t,u)
        if t==ck.RES['D'] and u[1]=='D':
            p+=sigma*extra/(2*self.mc['D'][t])
        return p
ck.Four=Extra
print("Strengthened sum hypothesis for sigma",bound)
check(path,Path(sys.argv[1]).resolve())
b=Q(808,1000);t=Q(5264,10000);r=(1+t)/2
v=2*r/(1+(b-r)**2/(r-b*b))-1
assert v>Q(498,1000) and v+t>bound
print("PASS t < .5264 for every hull nonedge")
