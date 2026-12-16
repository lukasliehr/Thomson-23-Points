"""Generate and validate the enlarged cover for the single candidate hull.
These 22 exterior comparisons are still required.
"""
from replay import *
def cover():
    obj=json.load(lzma.open(here/'candidate.xz'))
    width=obj['w']
    assert type(width)==int and width%100==0
    cuts=[]
    for p,o in enumerate(porg[37:],37):
        c=int((center[p]*10**9+A('.5')).floor().unique_fmpz())
        assert abs(center[p]*10**9-c)<1
        for sign in (-1,1):
            bound=c+sign*(width//100-1)
            assert sign*(A(bound)/10**9-center[p])<A(width)/scale
            assert A('.3122')<A(bound)/10**9<A('.808')
            cuts.append(dict(orbit=p,pair=list(o[0]),direction='<=' if sign<0 else '>=',boundary_e9=bound))
    assert len(cuts)==22
    return cuts
if __name__=='__main__':
    data=cover()
    dest=here/'open-slabs.json'
    if '--write' in sys.argv:dest.write_text(json.dumps(data,indent=1)+'\n')
    assert json.loads(dest.read_text())==data
    print('PASS cover only. Candidate hull 600, 22 exterior obligations remain.')
