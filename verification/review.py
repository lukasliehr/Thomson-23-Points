"""Independent audit of candidate-domain transport. Only the baseline C++ arithmetic is shared."""
import os,sys,ctypes as ct,multiprocessing as mp,itertools as it,math,json,lzma,hashlib,time
from pathlib import Path
import numpy as np
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ['N23_BASE'])
read=lambda path:json.loads((base/path).read_text())
line=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()[1755]
assert line[:1]==b'V'
bits=''.join(format(t-63,'06b')for t in line[1:])
edges=sorted((i,j)for j in range(23) for i in range(j) if bits[j*(j-1)//2+i]=='1')
assert len(edges)==63
with lzma.open(base/'stage3/remaining/charts.jsonl.xz') as f:
 row=next(z for z in map(json.loads,f) if z["queue_index"]==1755)
perm=row['chart_to_queue']
assert sorted(perm)==list(range(23)) and row['min5_index']==600
order=lambda u:tuple(sorted(perm[i]for i in u))
meta=read('candidate/graph.json')
assert all(int(order((i,j)) in edges)==meta['adjacency'][i][j] for i in range(23) for j in range(23))
G={tuple(g)for g in meta["automorphisms"]}
for g in G:
 assert sorted(g)==list(range(23))
 assert all(tuple(g[k] for k in h)in G for h in G)
 assert all(meta["adjacency"][i][j]==meta["adjacency"][g[i]][g[j]]for i in range(23)for j in range(23))
slabs=read('chamber/open-slabs.json')
assert slabs==row['exterior']
bnd=read('terminal/remaining.json')
assert [(w['orbit'],w['boundary_e9'])for w in bnd]==[(37,580598595),(38,591942365)]
orbits={};reps={};T={};q={}
for k in range(37,48):
 (s,)=filter(lambda a:a['orbit']==k and a['direction']=='<=',slabs)
 p=s['pair'];reps[k]=edges.index(order(p))
 o={edges.index(order((g[p[0]],g[p[1]])))for g in G}
 assert o=={edges.index(order(w))for w in meta['pair_orbits'][k]['entries']}
 orbits[k]=o
 T[k]=(1024*s['boundary_e9']+999999999)//1000000000
 q[k]=T[k]+{39:19,40:9}.get(k,0)
assert sorted(it.chain.from_iterable(orbits.values()))==list(range(63))
assert T[37]==595 and T[38]==607 and max(q.values())<=739
assert reps[37]==edges.index(order([2,6]))and reps[38]==edges.index(order([0,2]))
assert all(T[w['orbit']]*10**9>1024*w['boundary_e9'] for w in bnd)
print('group',len(G),'orbits',[len(o)for o in orbits.values()],'T',T,'q',q,flush=True)
setup=[400,400,410,438,432,456,494,552,570,622,611]
assert max(q[k]-setup[k-37]for k in range(39,48))==245
op={}
for mode in ['vector','metric']:
 lib=ct.CDLL('./'+mode+'.so')
 for e in [0,1]:
    f=lib.checkcov if e else lib.onbox
    f.argtypes=[ct.c_char_p]+[ct.c_void_p]*(3+e)
    f.restype=ct.c_int
    op[mode,e]=f
def cp(item):
    W,X=item
    e=int(W.size>4952);assert W.size==4952+945*e and X.shape==(63,2)
    assert W.flags.c_contiguous and X.flags.c_contiguous and np.all(X[:,0]<X[:,1])
    v=np.zeros(5)
    arg=[line,W.ctypes.data,v.ctypes.data,X.ctypes.data]
    if e:arg.append(W[4952:].ctypes.data)
    t=time.process_time()
    for j,key in enumerate(['vector','metric']):
       if op[key,e](*arg)==1:
          assert np.isfinite(v).all() and v[0]>0 and min(v[2],v[3])>0
          return float(v[0]),int(v[2]+v[3]),time.process_time()-t,j
    raise AssertionError('failed '+hashlib.sha256(W.tobytes()+X.tobytes()).hexdigest())
def blank(lo):
    assert len(lo)==11
    X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
    for k,t in enumerate(lo,37):X[list(orbits[k]),0]=t
    assert np.all(X[:,0]>=319)
    return X
def make(k,m,u,v,h=None):
    assert 0<=m<=420
    X=blank([u,v]+[max(319,min(T[j]-1,q[j]-m))for j in range(39,48)])
    if h is not None:X[reps[k],1]=h
    assert np.all(X[:,0]<X[:,1])
    return X
files={};jobs=[];selected=0;needed=[]
def words(raw):
   assert len(raw)%4==0
   return np.frombuffer(raw,'<u1').reshape(4,-1).T.copy().view('<i4').ravel()
class Block:
 def __init__(self,name):
    self.name=name
    blob=(base/name).read_bytes()
    self.sha=hashlib.sha256(blob).hexdigest()
    h,p=lzma.decompress(blob).split(b'\n',1)
    self.h=json.loads(h);self.begin=len(jobs)
    self.H=None;self.i=0;self.m=0;self.count=0;self.refs=0
    if type(self.h)==dict and 'm'in self.h:
        d=4*4952*self.h['n']
        self.H=words(p[d:]);p=p[:d]
    self.W=words(p)
 def go(self,node,X,kind='normal',active=False,path=''):
    global selected
    assert X.dtype==np.dtype('<i4')and (X[:,0]<X[:,1]).all()
    if type(node)==list:
       e,s,l,h=node
       assert type(e)==type(s)==int and 0<=e<63 and X[e,0]<s<X[e,1]
       a=X.copy();a[e,1]=s
       b=X.copy();b[e,0]=s
       self.go(l,a,kind,active,path+'1')
       self.go(h,b,kind,active,path+'0')
       return
    if kind=='toward':assert node is None;node=1
    assert type(node)==int and node in [0,1]
    if node==1 and kind=='prior':
       assert all(X[e,0]>=508 for e in orbits[37])
       assert all(X[e,0]>=510 for e in orbits[38])
       assert any(X[e,1]<=q[k]-125 for k in range(39,48)for e in orbits[k])
       self.refs+=1;return
    if node==1 and kind=='prefix':
       assert len(path)==19
       carry.append((path,X.copy()));return
    if self.H is not None:
       w=self.W[self.i:self.i+4952];self.i+=4952
       if node:
          w=np.concatenate([w,self.H[self.m:self.m+945]]);self.m+=945
    else:
       if kind not in ['floors','toward']:assert node==0
       n=4952+945*node;w=self.W[self.i:self.i+n];self.i+=n
    assert len(w)==4952+945*node
    jobs.append((w,X))
    stage=self.name.startswith(('crown/','toward/','paired/','beyond/blocks/high','beyond/blocks/trigger37-'))
    needed.append(not stage or active)
    self.count+=1
    selected+=int(active)
 def end(self):
    assert self.i==len(self.W) and self.count>0
    if self.H is not None:assert self.m==len(self.H)==945*self.h['m']
    if type(self.h)==dict:assert self.count==self.h['n']
    files[self.name]=(self.begin,len(jobs))
    print(self.name,self.sha,'leaves',self.count,'prior',self.refs,flush=True)
B=Block("floors/floors.xz")
low=[319]*11
for k,t,z,tree in B.h:
 assert 37<=k<=47 and len(z)==11 and all(319<=a<=b for a,b in zip(z,low))and low[k-37]<t<=828
 X=blank(z);X[reps[k],1]=t;B.go(tree,X,'floors');low[k-37]=t
B.end();assert low==setup
# Keep an independent account of score cases and triggers needed on the downward argument.
cover={};markers={}
def high(B,k,a,b,t,L,H,floor37=None):
    assert 39<=k<=47 and L<=a<b<=420
    X=make(k,b,633-L if floor37 is None else floor37,635-L,q[k]-a)
    use=a<H
    B.go(t,X,active=use)
    if use:cover.setdefault((L,k),[]).append((a,b))
def trig(B,k,P,L,t,kind='normal',x0=None,old=False,use=True):
    assert k in [37,38]
    u=594 if old else 633-(P if k==38 else L)
    X=make(k,L,u,635-L,633-P if k==37 else 635-P)
    if x0 is not None:assert X.tolist()==x0
    B.go(t,X,kind,use)
    if use:
       assert (L,k)not in markers
       markers[L,k]=(P,u,635-L,X[reps[k],1])
for P,L,H in [(38,49,60),(49,60,74),(60,74,90),(74,90,105)]:
 B=Block(f'paired/level{L}.xz')
 assert (B.h['prev'],B.h['level'])==(P,L)
 for k,a,b,t in B.h['cases']:
    if k>=39:high(B,k,a,b,t,L,H)
    else:
       assert (a,b)==(P,L)
       trig(B,k,P,L,t)
 B.end()
for P,L,H in [(90,105,125),(105,125,420)]:
 B=Block(f'beyond/blocks/high{L}.xz')
 assert B.h['level']==L
 for k,a,b,t in B.h['rows']:high(B,k,a,b,t,L,H)
 B.end()
 B=Block(f'beyond/blocks/trigger37-{P}-{L}.xz')
 (item,)=B.h['cases'];assert item[:3]==[37,P,L]
 trig(B,37,P,L,item[3]);B.end()
 B=Block('toward/'+('triggers.xz' if L==105 else 'trigger125.xz'))
 (item,)=B.h['stages'];assert item[:3]==[P,L,633-P]
 trig(B,38,P,L,item[4],'toward',item[3]);B.end()
B=Block('crown/crown.xz')
for p,l,cases in B.h['stages']:
 for k,a,b,t in cases:
    if k==38:
        assert (a,b)==(p,l)
        trig(B,k,p,l,t,old=True,use=l in [38,49])
    else:high(B,k,a,b,t,l,49 if l==38 else 0,594)
B.end()
u,v,H=508,510,420
for L,P in [(125,105),(105,90),(90,74),(74,60),(60,49),(49,38),(38,28)]:
    for k in range(39,48):
        start=L
        for a,b in sorted(cover[L,k]):assert a==start;start=b
        assert start>=H
    if L>38:
        p,x,y,z=markers[L,37];assert x<=u and y<=v and p==P and z==633-P
        u=z
    p,x,y,z=markers[L,38];assert x<=u and y<=v and p==P and z==635-P
    v=z;H=L
    print('after',L,'floors',u,v,'M below',H,flush=True)
assert (u,v,selected)==(595,607,5298)
B=Block('beyond/blocks/march150.xz');assert B.h['stem']=='march_150'
wanted=[k for k in range(39,48)if q[k]-low[k-37]>150]
assert [k for k,t in B.h['items']]==wanted
old=[380,380,388,414,410,438,476,530,552,604,594]
assert all(a<=b for a,b in zip(old,low))
for k,t in B.h['items']:
 X=make(k,420,483,485,q[k]-150)
 X[:,0]=np.maximum(X[:,0],blank(old)[:,0])
 B.go(t,X,'prior')
B.end();assert B.refs==3
B=Block('beyond/blocks/trigger38-125-150.xz')
(item,)=B.h['cases'];assert item[:3]==[38,125,150]
trig(B,38,125,150,item[3],use=False);B.end()
carry=[]
B=Block('outer/blocks/prefix.xz')
X=blank([319]*11);X[reps[38],1]=545
B.go(B.h['items'],X,'prefix');B.end();assert len(carry)==280
B=Block('outer/blocks/tails.xz')
assert [p for p,t in B.h['items']]==[p for p,X in carry]
for (_,t),(p,X) in zip(B.h['items'],carry):
 Y=blank(low);Y[reps[38],1]=485
 Z=np.array([np.maximum(X[:,0],Y[:,0]),np.minimum(X[:,1],Y[:,1])]).T.copy()
 B.go(t,Z)
B.end()
B=Block('outer/blocks/case37.xz')
X=blank(low);X[reps[37],1]=508;X[list(orbits[38]),0]=485
B.go(B.h['items'],X);B.end()
assert B.count==3209 and len(jobs)==len(needed)==15574 and sum(needed)==14470
print('PASS coverage',len(jobs),'stored leaves',sum(needed),'needed including',selected,'descent',flush=True)
if '--lists' in sys.argv:sys.exit(0)
chosen=[];newfiles={}
for name,(i,j) in files.items():
    use=[k for k in range(i,j) if needed[k]]
    if '--only-final' in sys.argv and name!='outer/blocks/case37.xz':continue
    if '--spot' in sys.argv:
        use=sorted(set(use[::49]+use[-1:]))
    newfiles[name]=(len(chosen),len(chosen)+len(use))
    chosen.extend(jobs[k] for k in use)
jobs=chosen;files=newfiles
print('arithmetic rows requested',len(jobs),flush=True)
with mp.Pool(int(os.environ.get("JOBS",8))) as pool:
    outputs=[]
    for result in pool.imap(cp,jobs,chunksize=1):
        outputs.append(result)
        if len(outputs)%500==0:print("verified rows so far",len(outputs),round(sum(z[2] for z in outputs),3),flush=True)
assert len(outputs)==len(jobs)
for name,(i,j)in files.items():
    rows=outputs[i:j]
    print('verified',name,j-i,'margin',min(w[0] for w in rows),'CPU',round(sum(w[2] for w in rows),3),flush=True)
print('PASS arithmetic',len(outputs),'minimum excess',min(w[0]for w in outputs),'boxes',sum(w[1] for w in outputs),'CPU',round(sum(w[2] for w in outputs),3),'fallback',sum(w[3] for w in outputs),flush=True)
