"""Trim numerical SOS columns and quantize, subject to a coefficient error budget."""
import json,lzma,sys
def reduce(B,step,tol):
    C=[[] for row in B]
    err=0
    for j,col in enumerate(zip(*B)):
        norm=sum(map(abs,col))
        if norm<tol:
            err+=norm**2
            continue
        v=[int(round(x/step))*step for x in col]
        err+=sum(abs(x-y) for x,y in zip(v,col))*(norm+sum(map(abs,v)))
        for i,x in enumerate(v):C[i].append(x)
    return C,err
def run(src,dst):
    d=json.load(lzma.open(src))
    for j,row in enumerate(d['squares']):
        ok=False
        for step,tol in [(10**5,10**8),(10**4,10**8),(10**4,5*10**7),(10**3,3*10**7),(10**3,10**7)]:
            v=[reduce(B,step,tol) for B in row]
            cost=sum(t*(1 if i==0 else 2) for i,(_,t) in enumerate(v))
            if cost<10**18:
                d['squares'][j]=[x for x,t in v];ok=True;break
    with lzma.open(dst,'wt') as f:json.dump(d,f,separators=(',',':'))
if __name__=='__main__':run(*sys.argv[1:3])
