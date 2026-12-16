"""Numerical selection of branch records. Only the complete interval verifier admits a tree."""
from forest import *
def solve(idx,budget=35):
    start=time.monotonic();C=Mesh(idx);counts=[]
    path=Path(f'g{idx}.npy')
    if not path.exists():path=Path(f'r1_{idx}.npy')
    P=np.load(path)
    orig=C.grid.copy()
    def visit(P,cuts):
        if len(counts)>=budget or len(cuts)>9:return None
        T=cell(C,cuts);counts.append(1)
        C.grid=orig.copy()
        for e,sg,t in cuts:
            if sg==0 and t>=528:C.grid[C.opp[e],1]=.498
        if cuts:
            e,side,m=cuts[-1]
            child=Path(f'child{idx}_{e}_{side}.npz')
            if len(cuts)==1 and side==1 and child.exists():P=np.load(child)['P']
            else:P=refine(C,P,T,steps=6)
            score=guess(C,P,T,n=26)
            print('node',idx,cuts,round(score,7),len(counts),round(time.monotonic()-start,1),flush=True)
            if score>.003:
                if score<.013:P=refine(C,P,T,steps=9)
                out=tryone(C,P,cuts)
                if out:return out
        order,gap=select(C,P)
        eligible=set(int(e) for e in order)-{e for e,sg,t in cuts}
        for e,sg,t in cuts:
            for f in C.edgeids:
                if e in f:eligible-=set(f)
        e=next(int(e) for e in order if e in eligible)
        if not cuts and idx==1037:e=20
        left=visit(P,cuts+[[e,1,566]])
        if left is None:return None
        right=visit(P,cuts+[[e,0,566]])
        return None if right is None else [e,566,left,right]
    tr=visit(P,[])
    if tr is not None:save(idx,tr)
    print('finish',idx,bool(tr),len(counts),round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
    for j in sys.argv[1:]:solve(int(j))
