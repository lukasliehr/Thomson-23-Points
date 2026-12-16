from perf import *
import struct
def write():
 with open('weights.bin','wb') as f:
  for n in range(19,24):
   for g in ['g%d_3_100'%n,'p%d'%n]:
    p=params(g)
    x=p['x'];mode=p['mode']
    assert p['deg']==4 and len(x)==6
    m=np.zeros((6,41))
    if mode==2:
     assert x.shape==(6,20)
     m[:,:5]=x[:,:5];m[:,9:24]=x[:,5:]
    else:
     assert mode==3 and x.shape==(6,41)
     m[:,:]=x
    f.write(m.astype('<f4').tobytes())
if __name__=='__main__':write()
