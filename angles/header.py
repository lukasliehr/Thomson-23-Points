"""Generate exact scaled C++ incidence tables for the certified corrections."""
import json
from pathlib import Path
from itertools import combinations_with_replacement
def make(path):
    d=json.loads(Path(path+'.json').read_text())
    colors=d['degrees']
    assert len(colors)==3
    pairs=list(combinations_with_replacement(colors,2))
    triples=list(combinations_with_replacement(colors,3))
    lines=[]
    for p,(i,j) in enumerate(pairs):
        for k,r in enumerate(colors):
            t=triples.index(tuple(sorted((i,j,r))))
            row=[d['floors'][t]]+[3*v for v in d['B'][3*p+k]]
            lines.append('    {'+', '.join(map(str,row))+'},')
    return 'inline constexpr Palette '+path+' = {'+str(colors[0])+', {'+', '.join(map(str,d['lam']))+'}, {\n'+'\n'.join(lines)+'\n}};\n'
pre="""#pragma once
#include <algorithm>
#include <cstdint>
// All 7 polynomial coefficients returned by edge are scaled by 3*10^12.
// x=(t-.56)/.26, increasing Chebyshev order. Arguments are actual degrees.
// For a whole triangulation add 2*pi / (420*10^12) times the sum over all
// vertices of offset(d). Never use a separator's third common neighbor as
// an opposite vertex. The two actual incident faces are required.
namespace n23_angles {
struct Palette {
    int first;
    std::int64_t lam[3], halfedge[18][7];
    int color(int d) const {return std::clamp(d,first,first+2);}
    const std::int64_t *at(int a,int b,int c) const {
        int i=color(a)-first,j=color(b)-first;
        if(i>j)std::swap(i,j);
        return halfedge[3*((i*(5-i))/2+j)+color(c)-first];
    }
    void edge(int a,int b,int c,int d,std::int64_t out[7]) const {
        auto x=at(a,b,c),y=at(a,b,d);
        for(int i=0;i<7;++i)out[i]=x[i]+y[i];
    }
    std::int64_t offset(int d) const {
        int c=color(d);
        return lam[c-first]*(420/c)*(d-c);
    }
};
"""
if __name__=='__main__':
    import sys
    p=Path('corrections.hpp')
    data=pre+''.join(make(k) for k in ('low','high','deg'))+'}\n'
    if '--check' in sys.argv:
        if data!=p.read_text():raise AssertionError('The C++ header differs from the JSON')
    else:p.write_text(data)
