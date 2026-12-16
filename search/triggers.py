"""Generate one orbit 37 or 38 trigger with a complete restartable binary tree."""
import numpy as np
from pathlib import Path
import mtree,os,sys
import crownspeed as quick
from measure import hot,offsets,orbit
if __name__=='__main__':
    k,a,b,name,cpus=sys.argv[1:6]
    k,a,b,cpus=map(int,(k,a,b,cpus))
    assert k in (37,38) and a<b
    X=hot(k,a,b,offsets(37,0))
    if k==38:X[orbit==37,0]=633-a
    os.environ.setdefault('H','55');os.environ.setdefault('B','22');os.environ.setdefault('G','85');os.environ.setdefault('ITS','.85')
    if not os.getenv('SLOW'):
        mtree.Cube=quick.Quick
        mtree.refine=quick.refine
        mtree.classify=quick.classify
    seed=Path('seeds')/('learn8_80.npy'if k==37 else 'learn0_80.npy')
    if len(sys.argv)>6:seed=Path(sys.argv[6])
    x=np.load(seed,allow_pickle=False)
    assert x.shape==(3871,)
    mtree.run_tree(X,x,name,cpus,int(os.getenv("DEPTH","35")),int(os.getenv("LIMIT","5000")))
