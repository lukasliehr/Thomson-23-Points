"""Generate the insertion-only variant using the additional certified face slack.
This variant must be used only with the peak angular coefficient, not a palette."""
from pathlib import Path
src=Path('group.h').read_text()
assert src.count('Wide total=0;')==1 and src.count('double val=203.930190663;')==1
src=src.replace('Wide total=0;', 'Wide total=(DEN*1974*(N-n))/100000;')
src=src.replace('double val=203.930190663;', 'double val=203.930190663-.01974*(N-graph.n);')
Path('bonus.h').write_text(src)
for file in ['group','divide','single']:
 text=Path(file+'.cpp').read_text().replace('#include "group.h"','#include "bonus.h"')
 text=text.replace('tab.read(argv[4]);','assert(string(argv[4])=="strong.gt"||string(argv[4])=="push.gt"); tab.read(argv[4]);')
 Path('b'+file+'.cpp').write_text(text)
