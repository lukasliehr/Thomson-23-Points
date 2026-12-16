from scout import *
import os
sys.path.insert(0,str(Path(os.environ.get("src",Path(__file__).resolve().parents[2]))/'faces'))
import faceLP
faceLP.b=.808; faceLP.c=.81
from scipy.optimize import minimize_scalar
T=faceLP.grid(35)
T=np.vstack([np.roll(T,j,axis=1) for j in range(3)])
r,a=rest(T)
angles=np.stack([rest(np.roll(T,j,axis=1))[1] for j in range(3)],-1)
def study(d):
 f=lambda x:-np.min(r+x*(a-2*np.pi/d))
 res=minimize_scalar(f,bounds=(-2.,2.),method='bounded',options={'xatol':1.e-10})
 x=res.x
 print(d,x,-f(x),-d*f(x))
 for i in [x-.00001,x+.00001]:
    j=np.argmin(r+i*(a-2*np.pi/d))
    print(T[j],r[j],a[j])
 return x
for i in [4,5,6,7,8]:study(i)
