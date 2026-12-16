"""List unresolved map keys after the main and supplemental replays."""
import sys,lzma
from pathlib import Path
from exact import size,cases
print('family,index,n4,max_degree,s,graph6')
paths=lzma.decompress(Path('paths.xz').read_bytes())
assert len(paths)%(size+1)==0
third=iter(paths[::size+1])
for family in ('small','min5'):
    from exact import src
    lines=(src/'maps'/(family+'.g6')).read_text().splitlines()
    def states(label):
        raw=lzma.decompress(Path(f'{family}-{label}.xz').read_bytes())
        assert len(raw)%(size+1)==0
        return iter(raw[::size+1])
    first,second=states('final'),states('extra')
    for i,A in cases(family):
        if next(first)==255 and next(second)==255 and next(third)==255:
            d=A.sum(1)
            print(family,i,int((d==4).sum()),int(d.max()),sum(max(int(v)-6,0) for v in d),lines[i],sep=',')
    assert next(first,None) is None and next(second,None) is None
assert next(third,None) is None
