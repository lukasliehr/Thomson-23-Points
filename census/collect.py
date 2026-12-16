import sys,collections, pathlib,re
root=pathlib.Path('chunks')
H=collections.Counter()
for n,k in zip(range(19,24),(1,2,8,24,96)):
 for i in range(k):
  p=root/f"{n}-{i}-{k}"
  z=0
  for line in p.with_suffix('.txt').read_text().splitlines():
   a,b,c,m=map(int,line.split())
   assert 0<=a<=n and 0<=b+c<=n and m>0
   assert 12-2*a+b+2*c>=0 and n-(a+b+c)-(12-2*a+b+2*c)>=0
   H[n,a,b,c]+=m;z+=m
  total=int(re.search(r'(\d+) triangulations generated',p.with_suffix('.log').read_text()).group(1))
  assert z==total
with open('degrees.csv','w') as f:
 print('n,n4,n7,n8,count',file=f)
 for key in sorted(H):print(*key,H[key],sep=',',file=f)
print('n,all,excess0,excess1,excess2,max7')
for n in range(19,24):
 print(n,sum(m for (j,a,b,c),m in H.items() if j==n),
       *(sum(m for (j,a,b,c),m in H.items() if j==n and b+2*c==h) for h in range(3)),
       sum(m for (j,a,b,c),m in H.items() if j==n and c==0),sep=',')
