"""Generate labelled numerical solver + fixed-point checker as in N18 study."""
import subprocess,sys
from pathlib import Path
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path('../references/study/zonal')
def build():
    s=(src/'fast16.cpp').read_text()
    s=s.replace('K=5, N=16, r[]={0,9,12,16,19,21}', 'K=6, N=23, r[]={0,11,17,22,26,30,34}')
    s=s.replace('double x[6]', 'double x[K+1]').replace('x[5]*a[4];','x[5]*a[4]+x[6]*a[5];')
    s=s.replace('pairs[120]', 'pairs[N*(N-1)/2]').replace('p<120','p<N*(N-1)/2')
    s=s.replace('92.911655303','203.930190663').replace('-.0019;', '-.004;')
    s=s.replace('.207,.098}', '.230,.139,.070}').replace('.025,.009}', '.025,.016,.009}')
    c=(src/'minimum16.cpp').read_text().replace('[16]','[23]').replace('i<16','i<23').replace('j<16','j<23')
    c=c.replace('ranks[l]>16','ranks[l]>23').replace('packed+=32','packed+=46').replace('packed,32','packed,46')
    Path('zonal23.cpp').write_text(s+'\n'+c)
    subprocess.run('g++ -DSUBDIVIDE -O3 -march=native -funroll-loops -std=c++20 -fPIC -shared zonal23.cpp -o zonal23.so'.split(),check=True)
if __name__=='__main__': build()
