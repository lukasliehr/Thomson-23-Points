"""Numerical dual search with restart, individually checked leaves and dyadic branch outputs."""
from measure import *
import multiprocessing as mp,time,heapq,json,itertools
tester=ct.CDLL('./cuts.so').onbox
tester.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];tester.restype=ct.c_int
def certify(w,X):
 v=np.zeros(5);Q=np.ascontiguousarray(X,dtype='<i4')
 ok=tester(src0[1755],w.ctypes.data,v.ctypes.data,Q.ctypes.data)
 return ok,v
def opt(q,w,steps,frac):
 os.environ['ITS']=str(frac)
 return q.fit(w,steps,1)
def sequence(k,a,b,start=38):
 off=offsets(start,0)
 return hot(k,a,b,off)
def save(p,v):
 tmp=p.with_suffix(p.suffix+'.tmp')
 tmp.write_bytes(v)
 os.replace(tmp,p)
def candidate(c,w):
 opts=c.points(w);X=c.X
 good=[e for e,(m,score) in opts.items() if score>.00005 and X[e,1]-X[e,0]>100 and X[e,0]<=625 and X[e,1]>=699]
 if not good:good=list(opts)
 if good:
    e=max(good,key=lambda r:opts[r][1]+(.000008 if orbit[r]==37 else 0))
    m=opts[e][0]
    m=max(X[e,0]+26,min(X[e,1]-26,m))
 else:
    e=int((X[:,1]-X[:,0]).argmax());m=int(X[e].sum()//2)
 assert X[e,0]<m<X[e,1]
 return int(e),int(m)
def fit_one(arg):
 path,t,X,prev=arg
 w=np.fromfile(path/f'n{t[:-1]}.bin','<i4') if t else np.fromfile(path/'init','<i4')
 st=time.process_time()
 q=Cube(X)
 ok=False;v=np.zeros(5)
 frac=float(os.environ.get("FRAC",.56))
 if prev<-.0006:
   raw,w=opt(q,w,4,frac)
 else:raw,w=opt(q,w,5,min(1.,frac+.18))
 if raw>.00014:ok,v=certify(w,X)
 if not ok and raw>-.00032:
    raw2,w2=opt(q,w,5,frac+.25)
    if raw2>raw:raw,w=raw2,w2
    if raw>.00012:ok,v=certify(w,X)
 if not ok and (.00005<raw<.00028 or len(t)>=12 and raw>-.00015):
    raw2,w2=opt(q,w,6,.86)
    if raw2>raw:raw,w=raw2,w2
    if raw>.00009:ok,v=certify(w,X)
 if ok:action=None
 else:action=candidate(q,w)
 save(path/f'n{t}.bin',w.tobytes())
 row=[action,float(raw),float(v[0]),time.process_time()-st]
 save(path/f'n{t}.json',json.dumps(row).encode())
 return row
def run(cases,cpus=8,depth=16,limit=25000):
 tic=time.monotonic()
 heap=[];running=[];serial=itertools.count();done={};tasks=0
 def push(id,t,X,raw):
    if len(t)>depth:
        print("deep",id,t,raw,flush=True)
        return
    heapq.heappush(heap,((-len(t),raw,next(serial)),id,t,X,raw))
 def add(id,t,X,y):
    action,raw,v,sec=y
    stats=done[id]
    stats[0]+=1;stats[1]+=action is None;stats[2]+=sec;stats[3]=min(stats[3],v if action is None else 1.)
    if action is not None:
       e,m=action
       assert X[e,0]<m<X[e,1]
       for k in (0,1):
          Q=X.copy();Q[e,k]=m
          push(id,t+str(k),Q,raw)
 for path,x,w in cases:
    path.mkdir(parents=True,exist_ok=True)
    if (path/'root').exists():assert np.array_equal(x,np.fromfile(path/'root','<i4').reshape((63,2)))
    else:
       save(path/'root',x.astype('<i4').tobytes());save(path/'init',w.tobytes())
    done[path]=[0,0,0.,1.]
    push(path,'',x,-.01)
 with mp.Pool(cpus) as pool:
    while heap or running:
       while len(running)<cpus and heap and tasks<limit:
          _,id,t,X,raw=heapq.heappop(heap)
          f=id/f'n{t}.json'
          if f.exists():add(id,t,X,json.loads(f.read_text()));continue
          running.append((pool.apply_async(fit_one,((id,t,X,raw),)),id,t,X));tasks+=1
       if not running:break
       ready=[]
       for task in running:
          z,id,t,X=task
          if z.ready():
             row=z.get()
             act,raw,v,sec=row
             add(id,t,X,row);ready.append(task)
             print('visit',id,t or '.',act,round(raw,7),round(v,8),round(sec,3),done[id][:2],len(heap),round(time.monotonic()-tic,2),flush=True)
       for task in ready:running.remove(task)
       if not ready:time.sleep(.02)
 print('end',[(str(p),d) for p,d in done.items()],len(heap),flush=True)
def initial(k,a,b):
 start=int(os.getenv("START",38))
 X=sequence(k,a,b,start)
 off=offsets(start,0)
 p=Path(f"roots/{start}_0_{k}_0_4.bin")
 w=np.fromfile(p,'<i4') if p.exists() else warm(k)
 _,w=Cube(X).fit(w,6,1)
 return Path(f"trees/{start}_{k}_{a}_{b}"),X,w
