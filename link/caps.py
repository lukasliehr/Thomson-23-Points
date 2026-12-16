"""Whole-graph necessary upper bounds on the smallest edge product. No arbitrary edge is fixed here."""
from verify import *
from collections import Counter
import hashlib
def capfile(file):
 t=time.process_time()
 i,a,raw=json.loads(lzma.decompress(file.read_bytes()))
 assert type(i)==int and type(a)==int and 0<=i<len(graphs) and i==int(file.stem) and graphs[i] in before
 assert 319<a<828 and len(raw)==4952 and all(type(y)==int and abs(y)<2**31 for y in raw)
 X=np.array(raw,dtype='<i4')
 domain=np.tile(np.array([a,828],dtype='<i4'),(63,1))
 v=np.zeros(5)
 ok=tester(graphs[i],X.ctypes.data,v.ctypes.data,domain.ctypes.data)
 assert ok and np.isfinite(v).all() and v[0]>0 and min(v[2],v[3])>0,(i,ok,v)
 return [i,a,round(a/1024,12),'%.13g'%v[0],int(v[2]+v[3]),round(time.process_time()-t,5),hashlib.sha256(file.read_bytes()).hexdigest()]
if __name__=='__main__':
 root=Path('ceilings')
 files=sorted(root.glob('*.xz'),key=lambda f:int(f.stem));assert files
 with Pool(int(os.environ.get('JOBS',4))) as pool:
    result=pool.map(capfile,files)
 assert len(set(v[0] for v in result))==len(files)
 print('queue_index,upper_numerator,strict_upper,excess,boxes,CPU,sha256')
 for row in result:print(*row,sep=',')
 print('PASS conditional',len(files),'profiles',sorted(Counter(y[1] for y in result).items()),'margin',min(float(y[3]) for y in result),'CPU',round(sum(y[5] for y in result),4),file=sys.stderr)
