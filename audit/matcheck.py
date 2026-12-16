"""Numerical audit, using a different basis for the equations at each vertex."""
import os,sys,time,itertools,numpy as np
from pathlib import Path
import scipy.linalg as la
from candidate_check import line
a=np.zeros((23,23),int)
for k,(j,i) in enumerate((j,i)for j in range(23)for i in range(j)):
 a[i,j]=a[j,i]=(line[1+k//6]-63)>>(5-k%6)&1
E=[(i,j)for i,j in itertools.combinations(range(23),2)if a[i,j]]
F=[(i,j,k)for i,j,k in itertools.combinations(range(23),3)if a[i,j]*a[i,k]*a[j,k]]
assert len(E)==63 and len(F)==42
# Order the spherical angles by face, but choose orthonormal null vectors
# for all the incidence equations in place of deleting the final corners.
D=np.array([[E.index(tuple(sorted(set(face)-{v})))for v in face]for face in F])
A=np.eye(23)[np.array(F)].reshape(126,23).T
T=la.block_diag(np.eye(63),la.null_space(A))
assert T.shape==(189,166)
index=np.concatenate([D,63+np.arange(126).reshape(42,3)],axis=1)
d1=np.array([0,1,2,0,1,0]);d2=np.array([0,1,2,1,2,2])
def sym(x):
 m=np.zeros((42,3,3))
 m[:,d1,d2]=m[:,d2,d1]=x.reshape(42,6)
 return m
def check(q):
 v=np.ldexp(q.astype(float),-28)
 x=v[:63][D];B=sym(v[63:315]);delta=v[315:693].reshape(42,3,3)*4.;W=sym(v[693:])
 # Independent derivative by differentiating the arccosine of the projected dot product.
 J=np.empty_like(W)
 for i in range(3):
    j,k=(i+1)%3,(i+2)%3
    r=np.sqrt((1-x[:,j]**2)*(1-x[:,k]**2))
    t=(x[:,i]-x[:,j]*x[:,k])/r
    J[:,i,i]=1./r
    J[:,i,j]=-x[:,k]/r+t*x[:,j]/(1.-x[:,j]**2)
    J[:,i,k]=-x[:,j]/r+t*x[:,k]/(1.-x[:,k]**2)
    J[:,i,:]/=-np.sqrt(1.-t[:,None]**2)
 J+=delta
 Y=np.concatenate([-J,np.tile(np.eye(3),(42,1,1))],axis=2)
 L=2.*(Y.transpose(0,2,1)@W@Y)
 L[:,:3,:3]+=B
 Z=np.zeros((189,189))
 np.add.at(Z,(index[:,:,None],index[:,None,:]),L)
 Q=T.T@Z@T
 ev=la.eigvalsh(Q,driver='evd')
 assert ev[0]>0
 return ev[[0,-1]]
