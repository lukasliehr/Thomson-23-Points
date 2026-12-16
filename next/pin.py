"""Connect the coefficients of the integer tests to the verified face functions."""
import sys,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
from big_tables import base,new,peak
def check(name,coeff):
 d=json.loads((base/'angles'/name).read_text())
 assert d['degrees']==[0] and len(d['lam'])==1 and len(d['B'])==len(d['floors'])==1
 assert coeff[0]==2*d['floors'][0]//3 and coeff[1:]==[2*x for x in d['B'][0]]
 print(name,'identity verified')
if not __debug__:raise RuntimeError('Assertions required')
check('anon.json',new);check('peak.json',peak)
assert hashlib.sha256(Path('weights.bin').read_bytes()).hexdigest()=='77da12b9f86203489945f6903e0625eb58ee47a1301379d69e042f4e3dc3a9d7'
assert sys.byteorder=='little'
assert 2*Q('.3122')**2-1 > Q('-.8051')
print('Template bytes and scales checked')
