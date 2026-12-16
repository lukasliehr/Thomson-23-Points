"""Price M in [125,150] under floors 483 and 485. M>=150 is handled separately."""
import march
from march import *
def roots150():
    ans=[]
    for k in range(39,46):
        X=shapeM(k,150,150,low=R5)
        X[r0[k],1]+=25
        w=np.fromfile(f'roots/d508_{k}_125_150.bin','<i4')
        ans.append((Path(f"trees/mid_{150}_{k}"),X,w))
    return ans
if __name__=="__main__":
    tree.fit_one=march.worker
    tree.run(roots150(),int(sys.argv[1]),depth=42,limit=int(sys.argv[2]))
