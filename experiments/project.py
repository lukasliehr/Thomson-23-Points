"""Generate numerical proposals for a graph-independent face weight."""
from bulk import *
import subprocess
def build():
 p=Path('../maps/zonal23.cpp').read_text()
 p=p.replace('void make(double a,double b){','void make(double a,double b){ extern double share[7];')
 p=p.replace('x[0]=-1/sqrt(2-2*s);','''x[0]=-1/sqrt(2-2*s);
            if(a>0){
              double h=(s-.56)/.26;
              double aa=1,bb=h;
              for(int i=0;i<7;i++){x[0]-=share[i]*aa;double cc=2*h*bb-aa;aa=bb;bb=cc;}
            }''')
 p=p.replace('struct Node{','double share[7];\nextern "C" void set(const double* v){for(int i=0;i<7;i++)share[i]=v[i];}\nstruct Node{')
 Path('project.cpp').write_text(p)
 subprocess.run(['g++','-std=c++20','-march=native','-O3','-ffast-math','-shared','-fPIC','project.cpp','-o','project.so'],check=True)
if __name__=='__main__':
 build()
 lib=ct.CDLL('./project.so')
 lib.minimize.argtypes=kernel()[0].argtypes;lib.minimize.restype=ct.c_double
 types=table_types(.3122,.53,.808,.338,.515)
 gs=dict(graphs('pilot',8))
 ok=set(dict(json.loads(Path('verified.json').read_text())))
 print('prior',len(ok))
 for k in [10,30,100]:
  F=np.load('share6_%d.npz'%k)['F']
  F[0]-=.00015
  for c in [.23,.45,.65,.1]:
   v=np.ascontiguousarray(2*c*F)
   lib.set(ct.c_void_p(v.ctypes.data))
   scr=[]
   for i in gs:
    if i in ok:continue
    V=np.empty((sum(RANKS),N))
    grid=np.ascontiguousarray(np.array(types,float)[domains(gs[i],types)])
    score=lib.minimize(grid.ctypes.data,V.ctypes.data,180,310,350,.025,3)
    scr.append(score)
   print(k,c,len(scr),sum(x>0 for x in scr),np.percentile(scr,[0,10,50,90]),flush=True)
