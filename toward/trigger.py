"""Verify one or several score bands in the candidate's orbit-38 calculation."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(os.environ["N23_BASE"])/"crown"))
from validate import *
def loadtrees(p):
 blob=lzma.decompress(p.read_bytes());a,b=blob.split(b'\n',1)
 info=json.loads(a);n=info['n']
 assert type(n)==int and n>0 and len(b)==n*5897*4
 w=np.frombuffer(b,'u1').reshape(4,-1).T.copy().view('<i4').reshape(n,5897)
 tasks=[];parts=[]
 def visit(t,X):
    if t is None:
       line=w[len(tasks)]
       tasks.append((line[:4952],X,line[4952:]));return
    assert type(t)==list and len(t)==4
    e,m,l,h=t
    assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
    left=X.copy();right=X.copy();left[e,1]=m;right[e,0]=m
    visit(l,left);visit(h,right)
 for a,b,h,X0,t in info['stages']:
    assert type(a)==type(b)==type(h)==int
    assert 28<=a<b<=315 and 319<=h<828
    X=root(38,a,b,635-b,635-a);X[list(group[37]),0]=h
    assert X.tolist()==X0
    start=len(tasks);visit(t,X)
    parts.append((a,b,h,start,len(tasks)))
 assert len(tasks)==n
 return tasks,parts
if __name__=='__main__':
 p=Path(sys.argv[1]);items,parts=loadtrees(p)
 assert [t[:3]for t in parts]==([(105,125,528)] if p.name=="trigger125.xz" else [(90,105,543)])
 with Pool(int(os.getenv('JOBS',6))) as pool:rows=pool.map(prove,items,chunksize=1)
 print('sha256',hashlib.sha256(p.read_bytes()).hexdigest())
 for a,b,h,i,j in parts:
    z=rows[i:j]
    print('PASS 38 band',a,b,'37 floor',h,'leaves',j-i,'excess','%.14g'%min(x[0] for x in z),'boxes',sum(x[1] for x in z),'CPU',round(sum(x[2] for x in z),4),'fallback',sum(x[3] for x in z))
 print('PASS trigger leaves',len(rows))
