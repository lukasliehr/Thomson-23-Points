"""Numerical proposal on a prescribed degree-colored family. Requires the study sources."""
from pathlib import Path
import os,sys,subprocess
root=Path(os.environ.get('src',Path(__file__).resolve().parents[1]))
s=(root/'references/study/zonal/fast16.cpp').read_text()
s=s.replace('K=5, N=16, r[]={0,9,12,16,19,21}', 'K=6, N=23, r[]={0,11,17,22,26,30,34}')
s=s.replace('double x[6]', 'double x[K+1]').replace('x[5]*a[4];','x[5]*a[4]+x[6]*a[5];')
s=s.replace('pairs[120]', 'pairs[N*(N-1)/2]').replace('p<120','p<N*(N-1)/2')
s=s.replace('92.911655303','203.930190663').replace('-.0019;', '-.004;')
s=s.replace('.207,.098}', '.230,.139,.070}').replace('.025,.009}', '.025,.016,.009}')
s=s.replace('struct Node{','double *co;\nstruct Node{')
s=s.replace('void make(double a,double b){','void make(double a,double b,int k){')
s=s.replace('x[0]=-1/sqrt(2-2*s);','''x[0]=-1/sqrt(2-2*s);
            if(a>0){
              double h=(s-.56)/.26;
              double aa=1,bb=h;
              for(int i=0;i<7;i++){x[0]-=co[7*k+i]*aa;double cc=2*h*bb-aa;aa=bb;bb=cc;}
            }''')
s=s.replace('double q, int seed){','double q, int seed, double* C){\n    co=C;')
s=s.replace('grids[2*p+1]);','grids[2*p+1],p);')
s=s.replace('    m.mu=.002; lbfgs','    if(seed==0)for(int i=0;i<L;++i)x[i]=out[i]/m.scale[i];\n    m.mu=.002; lbfgs')
Path('zonal23.cpp').write_text(s+'\n'+(root/'experiments/verify23.cpp').read_text())
subprocess.run('g++ -O3 -march=native -ffast-math -std=c++20 -fPIC -shared zonal23.cpp -o zonal23.so'.split(),check=True)
# Numerical oracle for joint fit of the angular and pair factors.
s=s.replace('namespace{','namespace{\ndouble *Gout=nullptr;')
s=s.replace('double y[M],m=-1e30;', 'double y[M],m=-1e30;')
s=s.replace('if(y[i]<=shift)continue;', 'if(y[i]<=shift){if(Gout)*Gout++=0;continue;}')
s=s.replace('double s=(y[i]-shift)/mu;', 'double s=(y[i]-shift)/mu;if(Gout)*Gout++=s;')
s+="""
extern "C" double joint(double* F,double* gf,double* samples,double* mass,double mu){
    Model m; arr x,g;
    std::copy(F,F+L,x.begin());
    m.mu=mu;
    for(int i=0;i<L;++i)m.scale[i]=1;
    for(int i=0;i<253;++i)for(int j=0;j<M;++j)
        std::copy(samples+(i*M+j)*7,samples+(i*M+j+1)*7,m.pairs[i].t[j].x);
    Gout=mass;
    double v=m.eval(x,g);
    Gout=nullptr;
    std::copy(g.begin(),g.end(),gf);
    return v;
}
"""
Path('joint.cpp').write_text(s)
subprocess.run('g++ -O3 -march=native -ffast-math -std=c++20 -fPIC -shared joint.cpp -o joint.so'.split(),check=True)
subprocess.run('g++ -DSUBDIVIDE -O3 -march=native -ffast-math -std=c++20 -fPIC -shared joint.cpp -o deeper.so'.split(),check=True)
