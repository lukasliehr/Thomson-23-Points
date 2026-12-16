"""Cross-check raw plantri totals and make the two census summaries."""
from collections import Counter
import csv
from pathlib import Path
import sys

def compare18():
    rows=Counter()
    for i in range(6):
        with Path('link-%d.txt'%i).open() as f:
            for line in f:
                if line.startswith('links '):
                    k,r,t4,t5,t6,x,y=map(int,line.split()[1:])
                    rows[k,r,t4,t5,t6,0]+=x
                    rows[k,r,t4,t5,t6,1]+=y
    with Path('links18.csv').open('w') as f:
        print('deficit,n4,mintri4,mintri5,mintri6,connectivity_ge4,connectivity_eq3',file=f)
        for k,r,i,j,l in sorted({s[:-1] for s in rows}):
            print(k,r,i,j,l,rows[k,r,i,j,l,0],rows[k,r,i,j,l,1],sep=',',file=f)
    sub=Counter()
    for row in csv.DictReader(Path('degree18.csv').open()):
        k,r=int(row['deficit']),int(row['n4'])
        sub[k,r,0]=int(row['connectivity_ge4'])
        sub[k,r,1]=int(row['connectivity_eq3'])
    with Path('baseline18.csv').open('w') as f:
        print('deficit,max_n4,connectivity_ge4,connectivity_eq3,total,link_ge4,link_eq3,link_total',file=f)
        allcounts=[0]*6
        for k in range(6):
            for r in range(19):
                for b in (0,1):
                    assert sum(m for (d,s,i,j,l,a),m in rows.items() if (d,s,a)==(k,r,b))==sub[k,r,b]
            lim=min(4+k,6)
            x,y=[sum(sub[k,r,a] for r in range(lim+1)) for a in range(2)]
            u,v=[sum(m for (d,s,i,j,l,a),m in rows.items() if (d,a)==(k,b) and s<=lim and i>=1 and j>=2 and l>=4) for b in range(2)]
            assert sum(1 for _ in Path(f'18-cut{k}.g6').open())==y
            counts=x,y,x+y,u,v,u+v
            print(k,lim,*counts,sep=',',file=f)
            allcounts=[a+b for a,b in zip(counts,allcounts)]
        print('total','',*allcounts,sep=',',file=f)
    print("N18 with d=2 and n4=6 removed", [a-c for a,c in zip(allcounts,[sub[2,6,0],sub[2,6,1],sub[2,6,0]+sub[2,6,1]]*2)])
    print('N18',allcounts,'all n4 rows agree with the d<=6 run.')

def compare17():
    data=Counter(); ref=Counter()
    for i in range(2):
        for line in Path('pent-%d.txt'%i).read_text().splitlines():
            k,h,r,v=map(int,line.split())
            data[k,h,r]+=v
    for row in csv.DictReader(Path('../census/17.csv').open()):
        k,h,r=[int(row[x]) for x in ('deficit','H','n4')]
        if k<=6 and h<=1:ref[k,h,r]+=int(row['count'])
    assert all(v>=ref[key] for key,v in data.items())
    assert all(data[key]>=v for key,v in ref.items())
    for row in csv.DictReader(Path('degree17.csv').open()):
        assert data[int(row['deficit']),0,int(row['n4'])]==int(row['total'])
    with Path('pentagon17.csv').open('w') as f:
        print('deficit,H,n4,connectivity_ge4,connectivity_eq3,total',file=f)
        for s in sorted(data):
            print(*s,ref[s],data[s]-ref[s],data[s],sep=',',file=f)
    with Path('baseline17.csv').open('w') as f:
        print('deficit,H0,H1,total',file=f)
        for i in range(7):
            x,y=[sum(data[i,h,r] for r in range(10)) for h in range(2)]
            print(i,x,y,x+y,sep=',',file=f)
        x,y=[sum(data[i,h,r] for i in range(7) for r in range(10)) for h in range(2)]
        print('total',x,y,x+y,sep=',',file=f)
    print('N17',x,y,x+y,'H=0 n4 rows agree with the triangular/quadrangular run.')
if __name__=='__main__':
    if not __debug__:raise ValueError('Run without -O')
    for n in sys.argv[1:]:
        {17:compare17,18:compare18}[int(n)]()
