from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check import *
import clarabel as cl
import scipy.sparse as sp
import numpy as np
def sos(F,degree=3):
    n=maxid[2*degree]
    cost=np.zeros(n)
    for i,v in enumerate(stripped(F)):
        if 1<=deg[i]<=2*degree:cost[i]=float(v)*1e6
    mrows=[];cc=[];dd=[];bb=[];cones=[]
    data=[]
    for h in range(-1,5):
        d=degree if h<0 else degree-1
        m=maxid[d]
        data.append((m,len(bb)))
        for i in range(m):
            for j in range(i+1):
                k=pairs[i][j]
                mult=1. if i==j else np.sqrt(2)
                mrows.append(len(bb));cc.append(k);dd.append(-mult)
                if h>=0:
                    u=idx[tuple(2*int(h==j) for j in range(5))]
                    mrows.append(len(bb));cc.append(pairs[k][u]);dd.append(mult)
                bb.append(0.)
        cones.append(cl.PSDTriangleConeT(m))
    mrows.append(len(bb));cc.append(0);dd.append(1.)
    bb.append(1.);cones.append(cl.ZeroConeT(1))
    G=sp.coo_matrix((dd,(mrows,cc)),shape=(len(bb),n)).tocsc()
    cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1e-7;cfg.tol_gap_rel=1.e-8;cfg.tol_feas=1.e-10
    res=cl.DefaultSolver(sp.csc_matrix((n,n)),cost,G,np.array(bb),cones,cfg).solve()
    parts=[]
    for n,start in data:
        i,j=np.tril_indices(n)
        M=np.empty((n,n))
        M[i,j]=M[j,i]=np.array(res.z[start:start+len(i)])/np.where(i==j,1,np.sqrt(2))
        d,V=np.linalg.eigh(M)
        U=(V*np.sqrt(np.maximum(d,0)))
        B=np.rint(U*1e9).astype(np.int64)
        parts.append(B.tolist())
    print('sos',res.status,res.obj_val,res.obj_val_dual,flush=True)
    return parts
def solve(h,m,co,st,fx):
    F=anchor(st,h,m,co,fx)
    for degree in (2,3):
        blocks=sos(F,degree)
        val=check_block(F,blocks)
        print('cell',h+37,m,degree,float(val)*1e6,'tail',float(F.r)*1e6,'constant',float(F.v[0])*1e6,flush=True)
        if val>A("0.000002"):break
    return blocks
if __name__=='__main__':
    data=json.load(open(sys.argv[1]+'.json'))
    co={(h,a):row for h,a,row in data['entries']}
    st=state()
    allcells=list(patterns(data['enabled']))
    i,k=map(int,sys.argv[2:4])
    sq={}
    for j in range(i,len(allcells),k):
        h,m=allcells[j]
        sq[j]=solve(h,m,co,st,data["fx"])
        json.dump(sq,lzma.open(sys.argv[1]+'_'+str(i)+'.xz','wt'))
