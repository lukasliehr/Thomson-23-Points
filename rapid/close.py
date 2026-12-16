"""Diagnose small positive margins with a tighter scalar pass on the same integer coefficients."""
from check import *
import check as direct
def setup():
 init()
 global tightlib,validate
 tightlib=ct.CDLL('./careful.so')
 validate=tightlib.onbox
 validate.argtypes=direct.ops[-1].argtypes;validate.restype=ct.c_int
def cross(row):
 i,j,g,grid,w=row
 z=one(row)
 if z[2]>=1.e-6:return None
 v=np.zeros(5)
 ok=validate(g,w.ctypes.data,v.ctypes.data,grid.ctypes.data)
 assert ok==1 and np.isfinite(v).all() and v[0]>0,(i,j,v)
 return i,j,z[2],v[0],int(v[2]+v[3])
if __name__=="__main__":
 partial='--partial' in sys.argv
 ids=[int(i)for i in sys.argv[1:]if i!='--partial']
 if not ids:
    f,k=('partial.log',4) if partial else ('replay.log',5)
    ids=[int(l.split()[1])for l in Path(f).read_text().splitlines()if l.startswith('proved ')and float(l.split()[k])<1.e-6]
 def source(i):
    if partial:
       from unfinished import parse
       return parse(Path('partial')/f'{i}.xz')[2]
    return tree(Path('trees')/f'{i}.xz')
 print('trees',ids,flush=True)
 with mp.Pool(int(os.environ.get('JOBS',3)),initializer=setup) as pool:
    records=list(pool.imap_unordered(cross,(r for i in ids for r in source(i)),chunksize=2))
 hits=sorted(t for t in records if t)
 assert all(t[3]>0 for t in hits)
 for t in hits:print('PASS leaf',*t)
 print('PASS diagnostic',len(records),'screened',len(hits),'tighter scalar passes')
