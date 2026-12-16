"""Numerical queue restricted to a previously split subtree."""
from stride import *
import heapq,itertools
def run_tree(X,init,name,jobs,depth,limit):
 path=Path(f"mtree/{name}")
 assert np.array_equal(X,np.fromfile(path/'root','<i4').reshape((63,2)))
 prefix=os.environ['PREFIX']
 assert prefix and all(v in '01' for v in prefix)
 for j in range(len(prefix)):
    assert json.loads((path/f'n{prefix[:j]}.json').read_text())[0] is not None
 done=[0,0,0.,1.];tic=time.monotonic();heap=[];running=[];tasks=0;serial=itertools.count()
 def push(t,Y,raw):
    if not (t.startswith(prefix)or prefix.startswith(t)):return
    if len(t)>depth:print("deep",t,raw,flush=True);return
    heapq.heappush(heap,((len(t),raw,next(serial)),t,Y,raw))
 def add(t,Y,y):
    action,raw,v,sec=y
    if len(t)>=len(prefix):
       done[0]+=1;done[1]+=action is None;done[2]+=sec;done[3]=min(done[3],v if action is None else 1.)
    if action is not None:
       e,m=action;assert Y[e,0]<m<Y[e,1]
       for k in (0,1):
          Q=Y.copy();Q[e,k]=m;push(t+str(k),Q,raw)
 push('',X,-.01)
 with mp.Pool(jobs) as pool:
    while heap or running:
       while len(running)<jobs and heap and tasks<limit:
          _,t,Y,raw=heapq.heappop(heap)
          f=path/f'n{t}.json'
          if f.exists():add(t,Y,json.loads(f.read_text()));continue
          assert t.startswith(prefix)
          running.append((pool.apply_async(worker,((path,t,Y,raw),)),t,Y));tasks+=1
       if not running:break
       ready=[]
       for task in running:
          z,t,Y=task
          if z.ready():
             row=z.get()
             act,raw,v,sec=row
             add(t,Y,row);ready.append(task)
             print('visit',name,t or '.',act,round(raw,7),round(v,8),round(sec,3),done[:2],len(heap),round(time.monotonic()-tic,2),flush=True)
       for task in ready:running.remove(task)
       if not ready:time.sleep(.02)
 print('end',prefix,done,len(heap),flush=True)
if __name__=="__main__":
    import stage
    stage.run_tree=run_tree
    a,b,l=map(int,sys.argv[1:4]);transition(a,b,l,sys.argv[4],sys.argv[5],int(sys.argv[6]))
