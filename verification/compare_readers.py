"""Check equality of the complete selected task multisets from two independent readers."""
import os,sys,hashlib,importlib.util
from collections import Counter
from pathlib import Path
assert __debug__
base=Path(os.environ['N23_BASE'])
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec)
    try:spec.loader.exec_module(value)
    except SystemExit as exc:
        if name!='review' or exc.code!=0:raise
    return value
sys.argv[:]=['review.py','--lists']
aux=module('review',Path(__file__).with_name('review.py'))
sys.argv[:]=['compare_readers.py']
def record(X,w):
    assert X.shape==(63,2) and X.dtype.str=='<i4' and len(w)in(4952*4,5897*4)
    return X.tobytes()+w
expected=Counter(record(X,w.tobytes())for (w,X),keep in zip(aux.jobs,aux.needed)if keep)
assert expected.total()==14470
del aux.jobs,aux.needed
descent=module('descent',base/'descent/descend.py')
floors=module('floorcheck',base/'floors/check.py')
outer=module('outer',base/'outer/verify.py')
import bridge,first,validate
assert aux.line==validate.line and aux.T==validate.T and aux.reps==validate.rep and aux.orbits==validate.group
observed=Counter()
def register(tag,items,n):
    assert len(items)==n
    for w,X,q in items:
       observed[record(X,w.tobytes()+(q.tobytes()if q is not None else b''))]+=1
    print('main',tag,n,flush=True)
register('floors',floors.unpack(base/'floors/floors.xz')[0],720)
register('descent',descent.collect(True)[0],5298)
register('bridge',bridge.decode('march')[0],1121)
register('trigger38',first.trigger(base/'beyond/blocks/trigger38-125-150.xz',125,150,38),1233)
for mode,n in [('prefix',1686),('tails',1203),('case37',3209)]:
    register(mode,outer.decode(mode)[0],n)
assert observed==expected
print('PASS exact task multisets',observed.total(),'different rows',len(observed),'sha256 of sorted raw row hashes',hashlib.sha256(b''.join(sorted(hashlib.sha256(z).digest() for z in observed.elements()))).hexdigest())
