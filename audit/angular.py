"""Numerical cross-check of the angular certificates entering the final candidate calculation."""
from pathlib import Path
import numpy as np,sys,os,time,importlib.util
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'descent'))
import descend,first
from matcheck import line,check
def load_file(path):
 spec=importlib.util.spec_from_file_location('floorcheck',path)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 return module
def rows():
 a=load_file(base/'floors/check.py')
 h,_,_=a.unpack(base/'floors/floors.xz')
 yield 'floors',h
 u,_=descend.collect(True)
 yield 'descent',u
 yield 'trigger38',first.trigger(base/'beyond/blocks/trigger38-125-150.xz',125,150,38)
def main():
 tick=time.process_time();total=0
 with Path('examples.dat').open('wb')as out:
    out.write(line)
    for name,all_rows in rows():
       data=[(w,X,q)for w,X,q in all_rows if q is not None]
       assert len(data)=={"floors":16,"descent":3134,"trigger38":1233}[name]
       print('angular matrices',name,len(data),'of',len(all_rows),flush=True)
       if not data:continue
       tests=np.array([check(q)for w,X,q in data])
       total+=len(data)
       print('positive eigenvalues, numerical extrema',name,tests[:,0].min(),tests[:,1].max(),flush=True)
       ids=np.unique(np.r_[np.linspace(0,len(data)-1,16,dtype=int),tests[:,0].argmin()])
       for k in ids:
          w,X,q=data[k]
          out.write(w.tobytes()+X.tobytes()+q.tobytes())
 print('matrices tested',total,'CPU',round(time.process_time()-tick,2),flush=True)
if __name__=='__main__':main()
