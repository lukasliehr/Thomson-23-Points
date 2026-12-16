"""Complement to a near cut on orbit 38."""
from tree import *
def level(k,a,b,bound=597):
 X=sequence(k,a,b)
 X[orbit==38,0]=bound
 return X
def examine(k,a,b,bound=597):
 X=level(k,a,b,bound)
 c=Cube(X);w=warm(k)
 raw,w=c.fit(w,7)
 tag=f'h{bound}_{k}_{a}_{b}'
 w.tofile(f"roots/{tag}.bin")
 print('probe',tag,round(raw,7),choices(c,w)[:2],round(time.process_time(),2),flush=True)
