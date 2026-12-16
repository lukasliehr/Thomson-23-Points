"""Distributed angular-metric search for a charged edge on the candidate."""
import os,sys
import mtree
from mtree import run_tree,np
from measure import *
def stage(start,k,a,b,tag,init,jobs,offset=None,adjustments=()):
 off=offsets(start,0) if offset is None else offset
 X=hot(k,a,b,off)
 for e,j,v in adjustments:X[e,j]=v
 os.environ.setdefault('H','55');os.environ.setdefault('B','22');os.environ.setdefault('G','85');os.environ.setdefault('ITS','.85')
 run_tree(X,np.load(init),tag,jobs,int(os.getenv("DEPTH","18")),int(os.getenv("LIMIT","5000")))
if __name__=='__main__':
 start,k,a,b=map(int,sys.argv[1:5]);tag=sys.argv[5];init=sys.argv[6];jobs=int(sys.argv[7])
 mods=[tuple(map(int,u.split(','))) for u in sys.argv[8:]]
 stage(start,k,a,b,tag,init,jobs,adjustments=mods)
