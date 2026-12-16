from wedge import *
from scanner import Scanner
def node(tag,t):
    path=Path(f"mtree/{tag}")
    X=np.fromfile(path/'root','<i4').reshape((63,2))
    seq=[]
    for j,k in enumerate(t):
       e,m=json.loads((path/f"n{t[:j]}.json").read_text())[0]
       seq.append((int(orbit[e]),e,int(k),m));X[e,int(k)]=m
    x=np.load(path/f'n{t}.npy')
    file=path/f'n{t}.center'
    prior=np.fromfile(file,'<f8') if file.exists() else home
    modify(x,prior,False)
    return X,x,prior,seq
def view(tag,t):
 X,x,prior,seq=node(tag,t)
 c=Scanner(X)
 z,v=constrained(X)
 print('node',tag,t,round(v,8),[int(y) for y in np.round(z[orbit<39]*1024)],'center shift',np.max(abs(home-center)),seq)
 print('choices',[(int(k),int(orbit[k]),int(center[k]*1024),int(z[k]*1024),m,float(round(v,5))) for k,(m,v) in list(profile(c,x).items())[:12]])
 print('constraint',r0[37],r0[38], [int(k) for k in np.flatnonzero(orbit<39)])
if __name__=='__main__':
 for arg in sys.argv[1:]:
    tag,t=arg.split(':');view(tag,t)
