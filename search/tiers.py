"""Price higher scored edges on the simultaneous lower restrictions for orbits 37 and 38."""
import tree,higher,os,sys
from paired import *
def roots(f):
    ans=[]
    for k,a,b,F in cases(f):
        name=f'd{F}_{k}_{a}_{b}'
        X=level(k,a,b,f);w=np.fromfile(f'roots/{name}.bin','<i4')
        ans.append((Path('trees')/name,X,w))
    return ans
if __name__=="__main__":
 tree.fit_one=higher.fit_one
 order=roots(int(sys.argv[1]))
 tree.run(order,int(sys.argv[2]),depth=int(os.getenv("DEPTH",35)),limit=int(sys.argv[3]))
