"""Refine active face samples on a uniform grid. Numerical proposals only."""
import numpy as np
from scipy.ndimage import minimum_filter
def seeds(vv,n,nloc=12):
    local=vv<=minimum_filter(vv.reshape(42,n,n,n),(1,3,3,3)).reshape(42,-1)
    ids=np.argpartition(vv+1.e5*(~local),nloc,axis=1)[:,:nloc]
    return np.where(local[np.arange(42)[:,None],ids],ids,vv.argmin(1)[:,None])
def move(vv,n,ids):
    j=np.arange(42)[:,None]
    stride=np.array([n*n,n,1])
    ij=(ids[...,None]//stride)%n
    step=((ij>0)&(ij<n-1))*stride
    idx=ids[...,None]
    f=vv[j,ids][...,None]
    l=vv[j[...,None],idx-step]
    r=vv[j[...,None],idx+step]
    d=(l+r)-2*f
    neg=(l-r)/2
    z=np.zeros_like(d)
    m=np.zeros((*z.shape,3))
    for k in range(3):
       for h in range(k):
         a,b=step[...,k],step[...,h]
         m[...,k,h]=m[...,h,k]=(vv[j,ids+a+b]-vv[j,ids+a-b]-vv[j,ids-a+b]+vv[j,ids-a-b])/4
    for _ in range(4):
       for k in range(3):
          c=neg[...,k]-(m[...,k,:]*z).sum(-1)
          z[...,k]=np.clip(c/np.maximum(d[...,k],1.e-13),-.88,.88)
    return (ij+z)/(n-1)
def active(vv,n,grid):
    ids=seeds(vv,n)
    good=np.argpartition(vv,29,axis=1)[:,:29]
    mini=move(vv,n,ids)
    base=np.tile(grid(3),(42,1,1))
    return np.concatenate([mini,grid(n)[ids],grid(n)[good],base],axis=1)
