from pathlib import Path
src=Path('color.cpp').read_text()
src=src.replace('struct Tagged{','#include "pathlabels.h"\nstruct Tagged{')
src=src.replace('if(s==7){take=id==SPOKE||id==0||id==CLOSE||id==OPP;main=false;}','assert(n==23);')
src=src.replace('   if(n==N)return;', '   if(n==N)return;')
src=src.replace('tab.read("strong.gt");','tab.read("paths.gt");')
src=src.replace('Graph g;g.parse(s);Factors','Graph g;g.parse(s);pathlabels(g);Factors')
src=src.replace('Tagged DD(g,P);ColorOpt', 'Tagged DD(g,P); assert(DD.num==253 && DD.primary.size()==253); ColorOpt')
Path('pathcolor.cpp').write_text(src)
