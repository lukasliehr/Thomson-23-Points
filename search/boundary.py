"""Numerically include tangencies to the necessary face-height surface in active sets."""
from physical import *
def boundary(Q,vv,n,lim,D):
 if os.getenv('MASK','0')!='1':return Q
 # Keep the original local minima. Where the next sample would be infeasible,
 # also test the exact cap boundary along the most promising coordinate.
 raw=Q[:,12:24]
 width=(lim[D,1]-lim[D,0])[:,None,:]/(n-1)
 x=raw-.6561
 u=.3439
 a=np.roll(x,-1,2);b=np.roll(x,1,2)
 radius=np.sqrt(np.maximum(0.,(u*u-a*a)*(u*u-b*b)))/u
 mid=a*b/u
 PLUS=(mid+radius-x)/width
 MINUS=(mid-radius-x)/width
 step=np.where(abs(PLUS)<abs(MINUS),PLUS,MINUS)
 first=lim[D,0][:,None,:]
 idx=np.rint((raw-first)/width).astype(int)
 st=np.array([n*n,n,1]);ptr=(idx*st).sum(2)
 ok=(abs(step)<1.)&(idx+step>=0.)&(idx+step<=n-1)&(idx-step>=0.)&(idx-step<=n-1)
 inward=ptr[:,:,None]-np.sign(step).astype(int)*st
 M=np.arange(42)[:,None]
 diff=vv[M[:,:,None],np.clip(inward,0,n**3-1)]-vv[M,ptr][:,:,None]
 score=np.where(ok,diff*abs(step),-1.)
 k=np.argmax(score,axis=2)
 add=np.where(np.arange(3)==k[:,:,None],step*width,0.)
 q1=raw+add
 choose=(score.max(2)>0.)&(slack(q1)>-1.e-12)
 Q[:,:12]=np.where(choose[:,:,None],q1,Q[:,:12])
 return cap(Q)
