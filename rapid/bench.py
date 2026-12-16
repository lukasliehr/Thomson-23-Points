from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'residual'))
from prove import *
import prove
init()
for x in sys.argv[1:]:
 f=Path('../residual/certs')/(x+'.xz')
 i,leaves=load(f)
 for j,(box,w) in enumerate(leaves[:int(os.getenv('N',5))]):
    t=time.process_time()
    v=np.zeros(5)
    ok=prove.ev(graphs[i],w.ctypes.data,v.ctypes.data,box.ctypes.data)
    dt=time.process_time()-t
    print(i,j,ok,np.round(v,8),round(dt,4),flush=True)
