"""Refine on the unresolved part of the fixed 256-map pilot. Check with bulk.py."""
from bulk import *
gs=dict(graphs('pilot',8))
types=table_types(.3122,.53,.808,.338,.515)
ok=dict(json.loads(Path('verified.json').read_text()))
for iter in [(400,700,1100),(800,1400,2400)]:
 for idx,A in gs.items():
  if idx not in ok:
   s,v,b=test(A,types,iter)
   if v>0:ok[idx]=b.hex()
 print(iter,len(ok),flush=True)
 Path('verified.json').write_text(json.dumps(sorted(ok.items())))
replay()
