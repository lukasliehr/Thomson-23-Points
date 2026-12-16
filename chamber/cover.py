"""Recompute the exterior slabs that remain after the simultaneous extension."""
from check import *
from slabs import cover

def needed():
    enabled=json.load(lzma.open(HERE/'extension.xz'))['enabled']
    assert enabled==[41,42,43,44,45,46,47]
    enabled=enabled[2:]
    original=cover()
    assert original==json.loads((BASE/'endgame/open-slabs.json').read_text())
    tasks=[m for m in original if not (m['direction']=='>=' and m['orbit'] in enabled)]
    assert len(tasks)==17 and sum(len(porg[i]) for i in enabled)==27
    for m in tasks:
        p=m["orbit"]
        if m["direction"]==">=" and p in (41,42):
            m["boundary_e9"]+=33000000
            assert A(m["boundary_e9"])/10**9-center[p]<A(".066")
    return tasks
if __name__=='__main__':
    data=needed()
    dest=HERE/'open-slabs.json'
    if '--write' in sys.argv:dest.write_text(json.dumps(data,indent=1)+'\n')
    assert json.loads(dest.read_text())==data
    print('PASS 5 upper restrictions removed on 27 edges, 12 upper widths doubled, 17 exterior obligations remain open.')
