"""Additional upper bounds on the smallest product, with complete closed child coverage."""
from verify import *
import hashlib
def prove(path):
 i,a,z=json.loads(lzma.decompress(path.read_bytes()))
 assert type(i)==type(a)==int and 319<a<828 and 0<=i<len(graphs) and path.stem==str(i)
 assert graphs[i] in before
 start=time.process_time();count=0;nodes=0
 def visit(x,grid):
    nonlocal count,nodes
    assert type(x)==list
    if len(x)==4:
        e,m,l,h=x;assert type(e)==type(m)==int and 0<=e<63 and grid[e,0]<m<grid[e,1]
        left=grid.copy();right=grid.copy()
        left[e,1]=m;right[e,0]=m
        return min(visit(l,left),visit(h,right))
    assert len(x)==4952 and all(type(b)==int and abs(b)<2**31 for b in x)
    w=np.array(x,dtype='<i4')
    v=np.zeros(5)
    assert tester(graphs[i],w.ctypes.data,v.ctypes.data,grid.ctypes.data)
    assert np.isfinite(v).all() and v[0]>0 and min(v[2],v[3])>0
    count+=1;nodes+=int(v[2]+v[3])
    return v[0]
 val=visit(z,np.tile(np.array([a,828],dtype='<i4'),(63,1)))
 return (i,a,count,nodes,'%.14g'%val,round(time.process_time()-start,5),hashlib.sha256(path.read_bytes()).hexdigest())
if __name__=='__main__':
 files=sorted(Path('conditional').glob('*.xz'))
 assert files
 with Pool(min(len(files),int(os.environ.get('JOBS',3)))) as pool:results=pool.map(prove,files)
 print('queue_index,upper_numerator,leaves,boxes,excess,CPU,sha256')
 for r in results:print(*r,sep=',')
 print('PASS conditional trees',len(results),'leaves',sum(r[2] for r in results),'CPU',sum(r[5] for r in results),file=sys.stderr)
