"""Score sibling census graph6 samples using the histogram rule.
For a fresh exact replay use --check PATH/bern. Fast mode uses saved replay logs.
"""
import json,argparse,math
from pathlib import Path
from fractions import Fraction
import numpy as np
from bins import histogram,rows
BASE=Path(__file__).parent.resolve()
def main():
 a=argparse.ArgumentParser()
 a.add_argument('--check',type=Path)
 a.add_argument('--input',type=Path,default=BASE.parent/'census')
 a.add_argument('--certs',type=Path,default=BASE/'certs')
 a.add_argument('--save',action='store_true')
 a.add_argument('ids',nargs='+')
 args=a.parse_args()
 print('using',args.ids)
 coeff=[];constant=[]
 for name in args.ids:
  path=args.certs/f'prop{name}.json'
  raw=json.loads(path.read_text())
  assert raw['degree']==[4,6] and raw['common']==[6,2] and raw['gap']==['-0.08','0.56']
  assert raw['theta']=='0.37' and raw['cap']=='0.744' and raw['n']==18 and not raw.get('degree_psd')
  if args.check:
   from verify_hist import Histogram,rational
   margin=rational(Histogram(path).check(args.check.resolve()))
  else:
   log=(args.certs/f'cert{name}.log').read_text().splitlines()[-1]
   assert log.startswith('PASS histogram base margin ')
   margin=Fraction(log.split()[-1])
  unit=2**raw['scale']
  coeff.append(raw['pair_table']);constant.append(math.ceil(margin*unit)-1)
  assert max(map(abs,coeff[-1]))*153+abs(constant[-1])<2**62
 coeff=np.array(coeff,dtype=np.int64);constant=np.array(constant,dtype=np.int64)
 print('r m sample after_m_V survivors excluded_percent excluded_individually')
 for r in range(7):
  p=args.input/f'18-r{r}.g6'
  G=rows(p)
  assert np.all(G.sum((1,2))==2*(48-r)) and np.all((G.sum(1)>=4)&(G.sum(1)<=6))
  H,v=histogram(G)
  ok=v<=min(6,4+r)
  # A contact with >2 common neighbors is outside the stated graph domain.
  assert not np.any(H.reshape(-1,2,5,7)[:,1,:,3:])
  H=H[ok];v=v[ok]
  scores=H@coeff.T+constant
  survives=(scores<0).all(1)
  print(r,48-r,len(G),len(v),int(survives.sum()),round(100*(1-survives.mean()),2),list(map(int,(scores>=0).sum(0))))
  if args.save: np.savez(f'bin{r+10}.npz',H=H[survives],v=v[survives])
if __name__=='__main__':main()
