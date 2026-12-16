"""Reconcile the specified tree trials. The tree program supplies the actual inequalities."""
from summary import *
from pathlib import Path
from itertools import chain
def emit(name,L):
 p=D/'queues'/name
 p.parent.mkdir(exist_ok=True)
 p.write_bytes(b''.join(g+b'\n' for g in L))
 print(name,len(L))
def replay_rows(L,log,output=None):
 raw=keys(log)
 assert len(raw)==len(L)+1
 left=[]
 for i,(r,g) in enumerate(zip(raw,L)):
  z=r.split();assert int(z[0])==i+1 and z[1] in (b'1',b'0')
  if z[1]==b'1':assert int(z[2])==2*int(z[3])-1
  else:left.append(g)
 assert int(raw[-1].split()[1])==len(L)
 assert int(raw[-1].split()[5])==len(left)
 if output:assert keys(output)==left
 return left
def trees(L,where,n,output):
 assert len(L)%n==0
 m=len(L)//n;out=[]
 for i in range(n):
  out+=replay_rows(L[i*m:i*m+m],f'logs/{where}/part{i:02}.log')
 assert keys(output)==out
 return out
def go():
 a=keys('results/hard23.p')+keys('results/fifth23.deg')
 b=keys('results/sixth23.g6')
 c=trees(a,'trees',16,'results/remaining.g6')
 e=trees(b,'trees6',8,'results/remaining6.g6')
 p=keys('results/treepilot')
 assert set(p)<=set(a)
 q=replay_rows(p,'logs/sub1','results/tail1')
 rest=set()
 for j in range(3):
  part=keys('results/deep%02d'%j)
  rest.update(replay_rows(part,f'logs/deep{j:02}',f'results/deep{j:02}.out'))
 assert sum((keys('results/deep%02d'%i) for i in range(3)),[])==q
 done=set(p)-rest
 for j in range(4):
  x=keys('results/check%d'%j)
  assert set(x)<=rest
  done.update(set(x)-set(replay_rows(x,f'logs/x{j}',f'results/more{j}')))
 h=keys('results/hold.g6');o=replay_rows(h,'logs/holdtree','results/hold.out')
 done.update(set(h)-set(o))
 assert len(set(a+b))==len(a+b)
 assert all(graphdef(g)==6 for g in b)
 print('additional pilot successes',len(done&set(c)),len(done&set(e)))
 remaining=[g for g in c+e if g not in done]
 print('order23 by defect',dict(sorted(Counter(graphdef(g) for g in remaining).items())))
 emit('order23-through-six.g6',remaining)
 emit('order23-sampled-above-six.g6',[g for g in o if graphdef(g)>6])
 ss=[]
 for j in range(2):
  x=keys('results/pole%02d'%j)
  left=replay_rows(x,f'logs/site{j:02}')
  z=keys(f'results/left{j:02}')
  assert [i.split()[:3] for i in left]==[i.split()[:3] for i in z]
  ss.extend(b' '.join(i.split()[:3]) for i in z)
 assert keys('results/pole00')+keys('results/pole01')==keys('results/live22')
 emit('order22-sites.txt',ss)
 print('order22 distinct cores',len(set(i.split()[0] for i in ss)))
if __name__=='__main__':go()
