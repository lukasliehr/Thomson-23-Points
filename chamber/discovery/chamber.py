import os,sys,time,itertools
from pathlib import Path
DCORE=Path(__file__).resolve().parents[2]/'endgame'/'discovery'
sys.path.insert(0,str(DCORE))
import bound as b
from bound import *
from numpy.polynomial.legendre import legval
from scipy.optimize import linprog
X=np.load(DCORE/'cn34.npz')
def fun(d,k,x):
    r=d.records[k]
    X0=center[r[1]]
    s,o=r[0],r[2]
    z1=np.r_[0,d.coef[s]@x];z2=np.r_[0,d.coef[o]@x]
    F0=d.g0[k]@x
    g0=d.gg[k]@x
    B=d.geqs[k]@x
    sides=[]
    for f,ax,j,v in r[-1]:
        i0=np.roll(X0[ax],-j)
        g=np.array([ang(i0+1j*1e-16*u).imag/1e-16 for u in np.eye(3)])
        dat=x[2*f*19:(2*f+2)*19].reshape(2,19)
        cf=(dat[j] if j!=2 else -dat.sum(0))[9:]
        sides.append((ax,j,v,g,ang(i0),cf))
    def eval(u):
        X=X0+u;t=X[:,0]; h=opp(X.T)
        out=(2-2*t)**-.5+(2-2*h)**-.5-x[-1]*((t-center[s])**2+(h-center[o])**2)
        out+=legval(t,z1)+legval(h,z2)
        out-=F0+u@g0+.5*np.sum((u@B)*u,axis=1)
        for ax,j,v,g,a0,cf in sides:
            a=ang(np.roll(X[:,ax].T,-j,axis=0))
            out+=a*x[d.asl.start+v]-x[d.theta]*sum(adj[rootv[v]])*(a-a0-np.roll(u[:,ax].T,-j,axis=0).T@g)**2
            r,t,w0=u[:,ax].T
            out+=w0*(w0*(cf[0]*w0+cf[1]*t+cf[4]*r)+t*(cf[2]*t+cf[5]*r)+cf[7]*r*r)+t*t*(cf[3]*t+cf[6]*r)+r*r*(cf[8]*t+cf[9]*r)
        return out
    return eval
