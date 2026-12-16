"""Combine the proof-run ledger. Arithmetic is performed in the individual checks.
This script checks case flow, populations and subset relations, not inequalities."""
import json,re,hashlib
from performance import D,ints,stages,add,count
from collections import Counter
import csv
root=D.parent
def keys(path):return (D/path).read_bytes().splitlines()
def graphdef(g):
 n=g[0]-63;assert n in (22,23)
 d=[0]*n
 for j in range(n):
  for i in range(j):
   k=j*(j-1)//2+i
   if ((g[1+k//6]-63)>>(5-k%6))&1:d[i]+=1;d[j]+=1
 assert min(d)>=4 and max(d)<=8 and sum(d)==6*n-12
 return sum(max(0,5-a,a-6) for a in d)
def portion(path):
 tasks=[stem for stem in path.split()]
 return add([stages(k,'log') for k in tasks])
def summarize():
 allgraphs=Counter()
 for rec in list(csv.reader(open(root/'census/degrees.csv')))[1:]:
  n,a,b,c,k=map(int,rec);allgraphs[n,a+b+2*c]+=k
 results={}
 def row(name,values):
  counts,cpu=values
  results[name]=dict(counts=counts,cpu_s=round(cpu,4))
  print(name,*counts,'CPU',round(cpu,4))
 for n,count0 in [(19,6),(20,12),(21,24)]:
  st=add([stages('campaign/%d-%d-%d'%(n,i,count0),'log') for i in range(count0)])
  assert st[0][0]==sum(k for (j,h),k in allgraphs.items() if j==n)
  q=add([stages('results/st21%02d'%i,'rlog') for i in range(3)]) if n==21 else stages('results/all%d'%n,'rlog')
  r=stages('results/all%d'%n,'blog clog')
  assert st[0][-1]==q[0][0] and q[0][-1]==r[0][0]==count('results/all%d.r'%n) and r[0][-1]==0
  row('all%d'%n,(st[0]+q[0][1:]+r[0][1:],st[1]+q[1]+r[1]))
 for n in (22,23):
  for k in (4,5,6):
   ext='log rlog '+('blog clog' if n==22 else 'slog')
   if k==4:v=stages(f'results/hard{n}',ext)
   else:
    sub='intervals' if k==5 else 'sixth';length={(22,5):2,(23,5):8,(22,6):6,(23,6):24}[n,k]
    codes=ext+(' low.log hi.log' if k==6 and n==23 else '')
    v=add([stages(f'logs/{sub}/k{n}.{i}',codes) for i in range(length)])
   assert v[0][0]==sum(c for (j,h),c in allgraphs.items() if n==j and (h==k or (k==4 and h<4)))
   if n==23 and k!=6:
    a=add([stages('results/'+b,'low.log hi.log deg.log') for b in (['h2300','h2301'] if k==4 else ['fifth23'])])
    assert v[0][-1]==a[0][0]
    v=(v[0]+a[0][1:],v[1]+a[1])
   row(f'order{n}_b{k}',v)
  tests=[];by=Counter();tailby=Counter();tails=[]
  for l in keys('logs/holdout/tasks'):
   j,i,m=map(int,l.split())
   if n!=j:continue
   stem='logs/holdout/k%d.%d'%(n,i)
   v=stages(stem,'log rlog '+('blog clog' if n==22 else 'slog low.log hi.log'))
   assert v[0][0]==int(keys(stem+'.generate')[-1].split()[0])
   o=keys(stem+'.tail');assert len(o)==v[0][-1]
   for g in o:tailby[graphdef(g)]+=1
   for r in keys(stem+'.log')[:-1]:
    a,b,c,d,e=r.split();by[int(c)]+=int(d)
   tests.append(v);tails.append(len(o))
  assert len(tests)==16
  z=add(tests)
  assert sum(by.values())==z[0][0] and min(by)>=6
  row(f'sample{n}',z)
  print('  tails',tails,'by defect',dict(tailby))
  results[f'sample{n}'].update(by_defect=dict(by),tail_by_defect=dict(tailby),tail_by_residue=tails)
 R=D/'results'
 L=keys('results/hard23.p')+keys('results/fifth23.deg')
 out=keys('results/remaining.g6')
 assert len(L)==len(set(L))==sum(results[f'order23_b{v}']['counts'][-1] for v in (4,5))
 assert count('results/sixth23.g6')==results['order23_b6']['counts'][-1]
 assert len(out)==len(set(out)) and set(out)<=set(L)
 lines=keys('logs/trees31')
 assert any(r.split()[0].decode()==hashlib.sha256((R/'remaining.g6').read_bytes()).hexdigest() for r in lines)
 CPU=0;ok=0;total=0
 for line in lines:
  if line.startswith(b'tested '):
   vs=line.split();total+=int(vs[1]);ok+=int(vs[3]);CPU+=float(vs[-1])
 assert total==len(L) and ok+len(out)==total
 row('trees31',([total,len(out)],CPU))
 for name,log in [('trees6','logs/sixthtrees'),('sites0','logs/site00'),('sites1','logs/site01'),('fixed22','logs/live22')]:
  data=[l.split() for l in keys(log) if l.startswith((b'tested ',b'maps '))]
  a,b=(5,9) if name=='fixed22' else (1,5)
  row(name,([sum(int(i[a]) for i in data),sum(int(i[b]) for i in data)],sum(float(i[-1]) for i in data)))
 pilots=set(keys('results/treepilot'));done=set()
 assert len(pilots)==96
 for k in (0,1,4):
  q=set(keys(f'results/tail{k}'));assert q<=pilots
  done|=pilots-q
 subset=set(keys('results/tail1'));rem={g for i in range(3) for g in keys(f'results/deep0{i}.out')}
 assert rem<=subset
 done|=subset-rem
 for i in range(4):
  x=set(keys(f'results/check{i}'));y=set(keys(f'results/more{i}'));assert y<=x<=rem
  done|=x-y
 print('extra low-defect closures from deeper pilot',len(done&set(out)))
 sites=keys('results/left00')+keys('results/left01')
 print('one-insertion sites',len(sites),'distinct cores',len(set(s.split()[0] for s in sites)))
 assert count('results/hard22.c')==results['order22_b4']['counts'][-1]
 assert sum(results[f'order22_b{k}']['counts'][-1] for k in (5,6))==0
 S=results['sample23'];extra=S['counts'][-1]-S['tail_by_defect'].get(6,0)
 n23extra=keys('results/sixth23.g6')
 assert all(graphdef(g)==6 for g in n23extra)
 hold=keys('results/hold.g6');held=set(keys('results/hold.out'))
 assert set(hold)>=held
 high=[g for g in hold if graphdef(g)>6]
 assert len(high)==extra
 lowercount=sum(c['counts'][0] for k,c in results.items() if k.startswith(('all','order')))
 sampled=sum(sum(m for d,m in results[f'sample{n}']['by_defect'].items() if d>6) for n in [22,23])
 print('full strata',lowercount,'additional high defect sample',sampled)
 sixth=set(keys('results/remaining6.g6'))
 assert sixth<=set(n23extra) and len(sixth)==results['trees6']['counts'][-1]
 done|=set(hold)-held
 open23=len(set(out)-done)+len(sixth-done)
 print('residual at order 23 through defect 6 including deeper trials',open23)
 print('sample d>6',len(high),'after deeper',len(set(high)&held))
 # In the time model use all high-defect samples INCLUDING b=6 to estimate the unmeasured stages.
 # This intentionally also charges the full, independently measured b=6 computation.
 projection=sum(c['cpu_s']*(256 if k.startswith('sample') else 1) for k,c in results.items())+2267.35
 print('extrapolated workload model CPU seconds',round(projection,1),'CPU hours',round(projection/3600,2))
 openest=open23+len(sites)+extra*256
 print('projected difficult cases before extra subtree runs',openest)
 for e in (8,16,24,32):print(e,'effective cores, seconds per residual',round((86400*e-projection)/openest,2))
 return results
if __name__=='__main__':summarize()
