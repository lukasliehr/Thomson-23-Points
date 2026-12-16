from steady import *
from diagnose import node
def capped(a,b,s):
 X=hot(37,a,b,offsets(37,0))
 Y=hot(37,38,s,offsets(37,0))
 X[orbit>=39]=Y[orbit>=39]
 return X
def trial(tag,t,scores):
   X,x,prior,seq=node(tag,t)
   for v in scores:
      modify(x,prior,False)
      Y=X.copy();Y[orbit>=39]=capped(125,150,int(v))[orbit>=39]
      c=Scanner(Y)
      a=c.scan(x,33)[0]
      y=frozen(c,x,4,.65)
      b=c.scan(y,33)[0]
      z=shifted_refine(c,y,int(os.getenv("STEP","4")))
      r=c.scan(z,41)[0]
      print(tag,t,v,round(a,7),round(b,7),round(r,8),flush=True)
if __name__=='__main__':
    os.environ.update(dict(H='52',B='22',G='85',DELTA='4'))
    for t in sys.argv[1:]:trial('a150',t,[125,135,150])
