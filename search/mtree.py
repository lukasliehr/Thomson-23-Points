from metricprice import *
from metricbase import refine
from tree import save
import multiprocessing as mp,time,heapq,itertools
def profile(c,x):
    n=21
    fix,_=decode(x);s=c.s;lim=c.lim
    y=expand(x[:-1008])
    r0,goal,M,vv,cost=c.sample(y,n)
    V0=lim[s.D,0][:,None,:]+sub(n)[None,:,:]*np.diff(lim,axis=1)[s.D,0][:,None,:]
    vv+=np.einsum('ijk,ik->ij',features2(V0),fix)
    u=np.zeros((63,n))
    for k in range(3):np.add.at(u,s.D[:,k],vv.reshape(42,n,n,n).min(tuple(z+1 for z in range(3) if z!=k)))
    u-=u.min(1,keepdims=True)
    cuts0=[]
    for e,r in enumerate(u):
      t=np.linspace(*c.X[e],n)
      for j in range(2,n-2):
        if min(t[j]-t[0],t[-1]-t[j])<25:continue
        score=r[j]-4*max(min(r[:j]),min(r[j+1:]))
        cuts0.append((score,e,int(round(t[j]))))
    chosen={}
    for score,e,m in sorted(cuts0,reverse=True):
      if e not in chosen:chosen[e]=(m,score)
    return chosen
def worker(args):
    path,t,X,prev=args;started=time.process_time()
    c=Cube(X);p=path/f'n{t}'
    tag=path/f'n{t[:-1]}.npy' if t else path/'init.npy'
    x=np.load(tag)
    ok=0;r0=-1e9
    for j in range(2):
       x=refine(c,x,5 if j or prev>-.00032 else 4)
       y,w,q,ret=classify(c,x,False,37)
       if y>r0:best=x;r0=y
       ok,v=ret
       assert ok!=-1,(t,y,ret)
       if ok or y<-.00024:break
       if j==0 and y<.00012:break
    if ok==1:
       save(p.with_suffix('.bin'),np.r_[w,q].astype('<i4').tobytes())
       action=None
    else:
       opts=profile(c,best)
       choices=[i for i in opts if orbit[i]<=38 and X[i,1]>719 and X[i,0]<610]
       if choices:e=max(choices,key=lambda i:opts[i][1]+(.00022 if orbit[i]==38 else 0))
       else:e=max(opts,key=lambda i:opts[i][1]-.00003*abs(opts[i][0]-center[i]*1024))
       m=opts[e][0]
       assert X[e,0]<m<X[e,1]
       action=[int(e),int(m)]
       np.save(p.with_suffix('.npy'),best)
    row=[action,float(r0),float(v[0]),time.process_time()-started]
    save(p.with_suffix('.json'),json.dumps(row).encode())
    return row
def run_tree(X,init,name,jobs,depth,limit):
 path=Path(f"mtree/{name}");path.mkdir(parents=True,exist_ok=True)
 if (path/'root').exists():assert np.array_equal(X,np.fromfile(path/'root','<i4').reshape((63,2)))
 else:X.astype('<i4').tofile(path/'root');np.save(path/'init.npy',init)
 done=[0,0,0.,1.];tic=time.monotonic();heap=[];running=[];tasks=0;serial=itertools.count()
 def push(t,Y,raw):
    if len(t)>depth:print("deep",t,raw,flush=True);return
    heapq.heappush(heap,((len(t),raw,next(serial)),t,Y,raw))
 def add(t,Y,y):
    action,raw,v,sec=y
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
 print('end',done,len(heap),flush=True)
if __name__=='__main__':
    os.environ.setdefault('H','55');os.environ.setdefault('B','22');os.environ.setdefault('G','85')
    run_tree(sequence(38,38,49),np.load('fits/a21.npy'),'tierB',int(sys.argv[1]),15,1200)
