"""One step of the joint score induction after the low37 test for this stage."""
from stage import *
def transition(a,b,lo37,tag,init,jobs):
 adjustments=[(int(e),0,lo37) for e in np.flatnonzero(orbit==37)]
 stage(38,38,a,b,tag,init,jobs,adjustments=adjustments)
if __name__=='__main__':
    a,b,l=map(int,sys.argv[1:4]);transition(a,b,l,sys.argv[4],sys.argv[5],int(sys.argv[6]))
