"""Generate new proof streams from branch logs. The independent replay never reads search files."""
from refinement import *
from check import N
import check as direct
def children(i,stage):
 tag,z=first(i)
 for h in range(1,stage):
    p=here/'streams'/f'{h:02d}/{i}.xz'
    if p.exists():
        z,_=read(p,i,tag,z);tag=sha(p)
 return tag,z
def nodes(i,logs):
 d={}
 for f in logs:
    for s in f.read_text().splitlines():
       p=s.split()
       if len(p)<6 or p[0]!='trial' or p[1].split('_')[0]!=f'p{i}':continue
       k=tuple(tuple(map(int,z.split('-')))for z in p[1].split('_')[1:])
       assert k not in d
       d[k]=(p[1],int(p[2]))
 return d
def archive(i,stage,until,depth=64):
 jet=here.parent/'jet'
 files=[jet/'logs/reg6',jet/f'logs/ext{i}']+[jet/f'logs/ext{i}{chr(k)}' for k in range(ord('b'),ord(until)+1)]
 d=nodes(i,files)
 d={k:v for k,v in d.items()if len(k)<=depth}
 def bitpair(seq):
    x=y=0
    for e,k,m in seq:
       assert m==576 and not ((x|y)>>e&1)
       if k:x|=1<<e
       else:y|=1<<e
    return x,y
 bymark={bitpair(k):k for k in d}
 ch={k[:-1]:k[-1][0]for k in d if k}
 tag,start=children(i,stage)
 assert len(bymark)==len(d)and all(b in bymark for b in start)
 ws=[]
 def root(seq):
    filename,ok=d[seq]
    if ok:
       if len(filename)>255:filename=filename.split('_')[0]+'h'+hashlib.sha256(filename.encode()).hexdigest()
       w=np.fromfile(jet/'memo'/filename,dtype='<i4')
       assert len(w)==4952
       ws.append(w)
       return None
    if seq not in ch:
       path=jet/'resolved'/(str(i)+'_'+hashlib.sha256(filename.encode()).hexdigest()[:18])/'proof.xz'
       if not path.exists():return False
       ind,state,t=json.load(lzma.open(path))
       assert ind==i and state==list(map(list,seq))
       def record(t):
          if len(t)==4:
             e,n,L,R=t
             return [e,n,record(L),record(R)]
          assert len(t)==4952 and all(type(a)==int and abs(a)<2**31 for a in t)
          ws.append(np.array(t,dtype='<i4'))
          return None
       return record(t)
    e=ch[seq]
    L,R=[root(seq+((e,k,576),))for k in (1,0)]
    return False if L is R is False else [e,L,R]
 forest=[root(bymark[z])for z in start]
 closed,left=descend(forest,start)
 assert len(closed)==len(ws)>0
 old=sum(v[1] for v in d.values())-len(ws)
 print('source',i,'records',len(d),'unextended leaves',sum(v[1] for v in d.values()),'new',len(ws),'remaining',len(left),flush=True)
 return [i,tag,forest],[(i,k,graphs[i],g,w)for k,(g,w)in enumerate(zip(boxes(closed),ws))]
def coarsen(w,j):
 x=w.copy();F=x[:3312].reshape(6,24,23)
 _,v,A=np.linalg.svd(F/2**25,full_matrices=False)
 for k in range(6):
    f=v[k,:,None]*A[k]
    f[v[k]<(.00235,.00016)[j]]=0
    f[f[:,0]<0]*=-1
    bits=np.r_[19,np.full(22,16)]+j*3;r=2.**bits[:,None]
    F[k,:23]=np.rint(f*r)*(2**25/r);F[k,23]=0
 for a,b,n in [(3312,3335,16),(3335,4091,16),(4091,4721,19),(4721,4910,19),(4910,4952,17)]:
    q=2**max(0,28-n-3*j)
    x[a:b]=np.rint(x[a:b]/q)*q
 return x
def reduce(item):
 i,j,line,g,w=item
 for r in (0,1,2):
    q=w if r==2 else coarsen(w,r)
    v=np.zeros(5)
    if direct.ops[0](line,q.ctypes.data,v.ctypes.data,g.ctypes.data):return j,r,q
 raise RuntimeError((i,j))
def emit(i,stage,until,n):
 folder=here/'streams'/f'{stage:02d}';folder.mkdir(exist_ok=True,parents=True)
 dest=folder/f'{i}.xz'
 assert not dest.exists()
 header,items=archive(i,stage,until,int(os.environ.get('DEPTH',64)))
 result=[None]*len(items)
 counts=[0]*3
 os.chdir(base/'rapid')
 with mp.Pool(n,initializer=init) as p:
    for j,r,w in p.imap_unordered(reduce,items):
       assert result[j]is None
       result[j]=w;counts[r]+=1
 assert all(v is not None for v in result)
 body=np.stack(result).view('u1').reshape(len(items),N,4).transpose(2,0,1).copy().tobytes()
 content=json.dumps(header,separators=(',',':')).encode()+b'\n'+body
 dest.write_bytes(lzma.compress(content,preset=2))
 print('encoded',i,counts,dest.stat().st_size,flush=True)
if __name__=='__main__':
 for i in map(int,sys.argv[4:]):emit(i,int(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
