"""Re-use the anchored three-point verifier with a labelled cycle."""
from pathlib import Path
import math,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'anchored'/'proof'))
import general as ck
from general import Q,test_box
def show(z):return int(z.numerator)/int(z.denominator)
def check(path,exe,d,mean):
 data=json.loads(Path(path).read_text())
 assert d in (5,6) and data['ring']==[d,mean]
 n=23;m=n-d
 b=Q(808,1000);a=Q(mean,1000)
 lo=d*a-(d-1)*b
 low=Q(((2*lo*lo-1)*100000-Q(1,2)).floor(),100000)
 assert 0<lo<b and -1<low<b
 ck.BOX={'S':(lo,b),'D':(low,b),'X':(Q(-1),b),'Y':(Q(-1),b)}
 ck.PAIRS={'S':d,'D':d,'X':d*m,'Y':math.comb(m,2)}
 ck.COUNTS={'SSD':d,'SXX':d*m,'DXX':d*m,'XXY':d*math.comb(m,2),'YYY':math.comb(m,3)}
 if d==5:
  ck.ROOTS['SDD']='AAA';ck.COUNTS['SDD']=5
 else:
  ck.TYPES['E']='AA';ck.RES['E']='EXX'
  ck.ROOTS.update(SDE='AAA',DDD='AAA',EXX='ABA')
  ck.COUNTS.update(SDE=12,DDD=2,EXX=3*m)
  ck.PAIRS['E']=3;ck.BOX['E']=(Q(-1),b)
 ck.MARKED_ORDER=data['M']
 assert 1<=ck.MARKED_ORDER<=12 and sum(ck.COUNTS.values())==math.comb(n,3)
 class Ring(ck.Four):
  def share(self,t,u):
   value=super().share(t,u)
   w,p,_=u
   if t==ck.RES[p] and p in 'SD':
    if p=='S':
     v=w-Q(13,20)
     old=v+Q(25,16)*v*v
     new=w-a
    else:
     old=-Q(13,20)*(w-Q(3,10))
     new=Q(0)
    value+=self.mu*(old-new)/self.mc[p][t]
   return value
 obj=Ring(path)
 bound=sum(ck.COUNTS[t]*v for t,v in obj.C.items())-sum(d*z[0][0]+m*z[1][1] for z in obj.Z)
 print('cycle',d,'mean',a,'raw',show(bound),flush=True)
 for t,h in ck.COUNTS.items():
  loss,count=test_box(t,*obj.polynomial(t),exe)
  print(t,'boxes',count,'loss',show(loss*h),flush=True);bound-=loss*h
 print('bound',show(bound),flush=True)
 assert bound>Q(203930190663,10**9)
 print('PASS every cycle of',d,'distinct labels has mean product below',a,flush=True)
if __name__=='__main__':check(sys.argv[1],str(Path(sys.argv[2]).resolve()),*map(int,sys.argv[3:]))
