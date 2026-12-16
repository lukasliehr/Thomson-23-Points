from scout47 import *
u,v,w=T.T
s0=(u<.53).astype(int)+(v<.53).astype(int)
r0=(w<.53).astype(int)
def hull_axis(z,p):
    # extrema after projecting minima onto angle in .003 bins
    bins=np.floor(a[z]*500).astype(int)
    out=np.full(2000,np.inf)
    np.minimum.at(out,bins,r[z])
    good=np.flatnonzero(z)
    return good[r[z]<=out[bins]+1e-10]
subset=np.unique(np.concatenate([hull_axis((s0==i)&(r0==j),0) for i in range(3) for j in range(2)]))
for d in [4,5,6,7,8]:
 scores=[]
 for spokes in range(max(d-7,0),d-2):
  for rim in range(d+1):
    ii=subset
    II=np.stack([np.ones(len(ii)),2*np.pi/d-a[ii],spokes/d-s0[ii]/2,rim/d-r0[ii]],-1)
    result=linprog([-1,0,0,0],A_ub=II,b_ub=r[ii],bounds=[(-100,100)]*4,method='highs',options={'threads':1})
    scores.append((round(result.x[0]*d,6),spokes,rim,*result.x[1:].round(5)))
 for row in sorted(scores)[:9]:print(d,*row)
