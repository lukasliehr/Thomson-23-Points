"""Export the unresolved comparison cover in chart coordinates."""
import csv,sys,json,lzma,io
from pathlib import Path
from fractions import Fraction as Q
if not __debug__:raise SystemExit('enable assertions')
p=Path(__file__).resolve().parent/'remaining'
with lzma.open(p/'charts.jsonl.xz','rt') as f:cases=[json.loads(line) for line in f]
buf=io.StringIO()
out=csv.writer(buf,lineterminator='\n')
out.writerow('task,queue_index,min5_index,kind,orbit,i,j,relation,numerator,denominator'.split(','))
used=set();n=0;c=0
for row in cases:
 i=row['queue_index'];assert i not in used;used.add(i)
 m=row['min5_index']
 if m==600:
    for v in row['exterior']:
        n+=1;c+=1
        out.writerow([n,i,m,'candidate',v['orbit'],*v['pair'],v['direction'],v['boundary_e9'],10**9])
 else:
    x,y=row['min_edge_strict_cap'];assert Q(x,y)<=Q('.545')
    for j,a in enumerate(row['chart']['edge_orbits']):
        n+=1;out.writerow([n,i,m if m is not None else '','minimum',j,*a[0],'<=',x,y])
assert len(used)==129 and c==17 and n-c==7186
file=p/'tasks.csv'
if '--write' in sys.argv:file.write_bytes(buf.getvalue().encode())
assert file.read_bytes()==buf.getvalue().encode()
print('PASS task cover',n-c,'alternative edge orbits +',c,'candidate comparisons')
