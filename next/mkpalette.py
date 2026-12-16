"""Generate the variant of the group verifier with degree-dependent prices.
Transformations affect only the initial term of each edge and the sum of offsets."""
from pathlib import Path
src=Path('group.h').read_text()
s=src[src.index('struct Domains{'):]
for a,b in [('Domains','Tagged'),('GroupOpt','ColorOpt')]:s=s.replace(a,b)
s=s.replace(' const Graph& g;',' const Graph& g;\n Choice colors;')
s=s.replace('Tagged(const Graph& G):g(G),n(g.n){','Tagged(const Graph& G,const Palette& P):g(G),n(g.n){\n  colors.build(G,P);')
s=s.replace('Wide total=0;', 'Wide total=colors.add;')
s=s.replace('for(auto& w:tab.rows[id]){','''int row=0;
       for(auto& w:tab.rows[id]){
           auto* term=id==EDGE?colors.E[i][j]->cost[row]:w.b[0];row++;''').replace('(__m256i*)w.b[0]', '(__m256i*)term')
s=s.replace('double val=203.930190663;', 'double val=203.930190663-double(dom.colors.add)/double(DEN);')
s=s.replace('auto a=vec(T[j][0]);','''auto a=vec(T[j][0]);
         if(s==EDGE){
           alignas(64) float costs[16]{};
           for(int i=0;i<min(16,count-base);i++)costs[i]=dom.colors.E[ids[i].a][ids[i].b]->prices[grid][j];
           a=_mm512_load_ps(costs);
         }''')
p=Path('group.cpp').read_text()
p=p.replace('Domains DD(g);GroupOpt','Tagged DD(g,P);ColorOpt')
p=p.replace('Model m[5][2];GroupTable tab;', 'Model m[5][2];GroupTable tab; Palette P; P.read(argv[4]);').replace('tab.read(argv[4]);','tab.read("strong.gt");')
Path('color.cpp').write_text('#include "palette.h"\n'+s+'\n'+p)
