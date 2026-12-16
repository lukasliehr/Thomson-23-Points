"""Numerical exploration only."""
import os,sys
from pathlib import Path
src=Path(os.environ.get("src",Path(__file__).resolve().parents[1]))
s=(src/"angles/build.py").read_text()
exec(s)
s=Path("joint.cpp").read_text().replace('constexpr double stopping=-.004;', 'constexpr double stopping=-1e30;').replace('constexpr int grid=40','constexpr int grid=40')
# All pairs receive a degree-six correction in product or rescaled product.
s=s.replace('if(a>0){','{').replace('double h=(s-.56)/.26;','double h=a>0?(s-.56)/.26:s;')
s=s.replace('for(int i=0;i<7;i++){','for(int i=0;i<7;i++){')
Path("time.cpp").write_text(s)
subprocess.run("g++ -DSUBDIVIDE -std=c++20 -ffast-math -O3 -march=native -fPIC -shared time.cpp -o time.so".split(),check=True)
s=s.replace('for(int i=0;i<7;i++)','for(int i=0;i<17;i++)').replace('co[7*k+i]','co[17*k+i]')
Path('high.cpp').write_text(s)
subprocess.run("g++ -DSUBDIVIDE -std=c++20 -ffast-math -O3 -march=native -fPIC -shared high.cpp -o high.so".split(),check=True)
