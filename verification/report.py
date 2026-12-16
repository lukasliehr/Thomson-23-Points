"""Summarize a completed parallel.sh run. The computations themselves are essential."""
from pathlib import Path
from datetime import datetime
import re,sys,json
if not __debug__:raise SystemExit('enable assertions')
where=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'run'
def contents(f):return (where/f).read_text()
def clock(f):return datetime.fromisoformat(contents(f).strip())
def secs(s):
    m,t=s.rstrip('s').split('m')
    return 60*int(m)+float(t)
stages='bulk compact endpoint exterior inputs shared regular audit'.split()
logs={};timings={}
for k in stages:
    assert contents(k+'.status').strip()=='0',k
    logs[k]=contents(k+'.log')
    assert logs[k] and 'Traceback (most recent call last)' not in logs[k],k
    entries=dict(r.split()for r in contents(k+'.time').splitlines() if r.startswith(('real','user','sys')))
    timings[k]={s:round(secs(entries[s]),3) for s in ('real','user','sys')}
counts=re.findall(r'^span(\d+-\d+)/z(\d+) done$',logs['bulk'],re.M)
required=[(a,str(i))for a,n in [('0-6',64),('7-10',144),('11-14',192)]for i in range(n)]
assert sorted(counts)==sorted(required)
survivors=list(map(int,re.findall(r'^PASS (\d+) records, covered by recorded final keys$',logs['bulk'],re.M)))
assert len(survivors)==3 and all(a<=b for a,b in zip(survivors,[5391,212,0]))
assert 'covered 20 remaining' in logs['regular']
assert 'PASS graph union' in logs['audit'] and 'degree-three vertex excluded' in logs['audit']
assert 'PASS coverage only 43 leaves on graph 486' in logs['audit']
for s in ['PASS simple 5214 leaves 5214','PASS trees 374 leaves 19325','PASS partial 3 graphs 2867 closed leaves',
          'PASS intervals and coverage 7785 additional leaves','PASS graph 486, leaves 43']:
    assert s in logs['compact'],s
assert 'PASS additional upper widths' in logs['endpoint'] and 'PASS signed leaves 1400' in logs['endpoint']
assert logs['shared'].count('PASS (')==10
assert 'PASS N=23 Gram radius 0.37' in logs['inputs'] and 'PASS all 32 face tests' in logs['inputs']
energy,=re.findall(r'E_floor_100=(203\.\d{100})',logs['inputs'])[:1]
assert energy.startswith('203.93019066287853616257')
for s in ['leaves 720 minimum','PASS descent 5298','PASS march leaves 1121','PASS 38 125 150 leaves 1233',
          'PASS prefix leaves 1686','PASS tails leaves 1203','PASS case37 leaves 3209','PASS all candidate exterior comparisons']:
    assert s in logs['exterior'],s
wall=(clock('end')-clock('start')).total_seconds()
assert wall>0
result={'start':contents('start').strip(),'end':contents('end').strip(),'elapsed_seconds':round(wall,3),
        'timings_seconds':timings,'graph_residues':len(counts),'fresh_survivors':survivors,
        'terminal_signed_leaves':1400,'exterior_signed_leaves':14470,'energy_lower_open':energy,
        'energy_width':'1e-100','stages_passed':stages}
print(json.dumps(result,indent=2))
