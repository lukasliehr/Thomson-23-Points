/* Independent long double derivative regression using dual numbers. */
#include "m_probe.cpp"
#include <random>
#include <iomanip>
using R=long double;
struct Jet {
    R x,g[3]{};
    Jet(R v=0,int j=-1):x(v){if(j>=0)g[j]=1;}
};
Jet operator+(const Jet&a,const Jet&b){ Jet q=a.x+b.x;for(int j=0;j<3;j++)q.g[j]=a.g[j]+b.g[j];return q; }
Jet operator-(const Jet&a,const Jet&b){ Jet q=a.x-b.x;for(int j=0;j<3;j++)q.g[j]=a.g[j]-b.g[j];return q; }
Jet operator*(const Jet&a,const Jet&b){ Jet q=a.x*b.x;for(int j=0;j<3;j++)q.g[j]=a.g[j]*b.x+b.g[j]*a.x;return q; }
Jet operator/(const Jet&a,const Jet&b){ Jet q=a.x/b.x;for(int j=0;j<3;j++)q.g[j]=(a.g[j]-q.x*b.g[j])/b.x;return q; }
Jet rootj(const Jet&a){assert(a.x>0);Jet q=sqrtl(a.x);for(int j=0;j<3;j++)q.g[j]=a.g[j]/(2*q.x);return q;}
Jet angle(const Jet&a){assert(fabsl(a.x)<1);Jet q=acosl(a.x);for(int j=0;j<3;j++)q.g[j]=-a.g[j]/sqrtl(1-a.x*a.x);return q;}
Jet absj(const Jet&a){return a.x<0?(-1)*a:a;}
Jet posj(const Jet&a){return a.x<0?Jet(0):a;}
Jet clipj(const Jet&a){return a.x>1?Jet(1):posj(a);}
using TH=array<Jet,3>;
TH angles(const TH&q){
 TH a;
 for(int i=0;i<3;i++){
    auto u=q[i],v=q[(i+1)%3],w=q[(i+2)%3];
    a[i]=angle((u-v*w)/rootj((1-v*v)*(1-w*w)));
 }
 return a;
}
R dy(int t,int p=28){return ldexpl(R(t),-p);}
void chk(B box, R x){
 if(!isfinite(x)||!(box.a<=x&&x<=box.b)){
    cerr<<setprecision(28)<<"MISMATCH "<<box.a<<" <= "<<x<<" <= "<<box.b<<endl;abort();
 }
}
void chk(Eight::V box,int lane,R x){chk(B(box.a[lane],box.b[lane]),x);}
struct Ref{
 int v[3],e[3],sg[3],n;
 R c[3],a[3],G[3][3],Bf[3][3],W[3][3];
 const Cert* cert;
 i64 (*Z)[23][6];
 Jet value(TH t)const{
    const R pk=acosl(-1.L);
    const auto &w=*cert;
    TH A=angles(t);
    Jet D=rootj(1+2*t[0]*t[1]*t[2]-t[0]*t[0]-t[1]*t[1]-t[2]*t[2]);
    Jet R0[3],out;
    for(int i=0;i<3;i++){
       Jet x=t[i],y=t[(i+1)%3],z=t[(i+2)%3];
       Jet J=(1+x-y-z)/D;
       Jet f=.5L/rootj(2-2*x)+dy(w.lambda[v[i]])*(A[i]-23*pk/63);
       int a1=v[(i+1)%3],a2=v[(i+2)%3];
       Jet p0=1,p1=x;
       for(int l=1;l<=6;l++){
          f=f-ldexpl(R(Z[a1][a2][l-1]),-50)*p1;
          Jet p2=((2*l+1)*x*p1-l*p0)/(l+1);p0=p1;p1=p2;
       }
       Jet u=(x-.56L)/.26L;p0=1;p1=u;
       for(int l=1;l<=10;l++){
          f=f+sg[i]*dy(w.beta[e[i]][l-1])*p1;
          Jet p2=2*u*p1-p0;p0=p1;p1=p2;
       }
       static const R knot[]={.808L,.808L,.47L,.51L,.56L,.63L};
       for(int l=0;l<12;l++){
          int k=l%6;
          Jet h=(knot[k]-x)/(knot[k]-.3122L);
          if(k>=2)h=posj(h);
          h=h*h;if(k==1)h=h*h;
          f=f-dy(w.q[e[i]][l])*h*J/(l>=6?1+10*absj(J):Jet(1));
       }
       auto coeff=w.opposite[e[i]];
       R aa=dy(coeff[0]),bb=dy(coeff[1]),zz=dy(coeff[2]);
       auto u0=clipj((.69L-x)/.24L);u0=u0*u0*(3-2*u0);
       f=f+u0*(aa*((y+z)/rootj(2+2*x)-.75L)-zz/2)+(1-u0)*bb*(D/rootj(1-x*x)-.6L);
       out=out+f;
       R0[i]=A[i]-a[i];
       for(int j=0;j<3;j++)R0[i]=R0[i]-G[i][j]*(t[j]-c[j]);
    }
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)
       out=out-.5L*Bf[i][j]*(t[i]-c[i])*(t[j]-c[j])-W[i][j]*R0[i]*R0[j];
    return out;
 }
};
int main(){
 assert(fegetround()==FE_TONEAREST&&(_mm_getcsr()&0x8040)==0);
 static_assert(sizeof(CovData)==945*4);
 ifstream input("examples.dat",ios::binary);
 string line(44,' ');assert(input.read(line.data(),44));Graph23 graph;graph.read(line);
 size_t tests=0,comparisons=0,records=0;
 mt19937_64 gen(251235);
 Cert w;int X[63][2];CovData q;
 while(input.read((char*)&w,sizeof w)){
    assert(input.read((char*)&X,sizeof X)&&input.read((char*)&q,sizeof q));
    i64 Z[23][23][6]{};
    for(int i=0;i<23;i++)for(int j=0;j<23;j++)for(int l=0;l<6;l++)
      for(int k=0;k<24;k++)Z[i][j][l]+=i64(w.factor[l][k][i])*w.factor[l][k][j];
    Covariance cov;assert(cov.setup(graph,q));
    int count=0,W[63]{},degree[23]{};R sum[23]{};
    Ref all[42];
    for(int i=0;i<23;i++)for(int j=i+1;j<23;j++)for(int k=j+1;k<23;k++){
       if(!(graph.adj[i]>>j&1)||!(graph.adj[j]>>k&1)||!(graph.adj[i]>>k&1))continue;
       auto& r=all[count];r.cert=&w;r.Z=Z;r.n=count;
       r.v[0]=i;r.v[1]=j;r.v[2]=k;
       TH center;
       for(int h=0;h<3;h++){
          r.e[h]=graph.ids[r.v[(h+1)%3]][r.v[(h+2)%3]];
          int e=r.e[h];r.sg[h]=W[e]++==0?1:-1;
          r.c[h]=dy(q.center[e]);center[h]=Jet(r.c[h],h);
       }
       TH alpha=angles(center);
       for(int h=0;h<3;h++){
          r.a[h]=alpha[h].x;sum[r.v[h]]+=r.a[h];degree[r.v[h]]++;
          for(int u=0;u<3;u++){
             r.G[h][u]=alpha[h].g[u]+dy(q.shift[count][h][u],26);
             int a=min(h,u),b=max(h,u);
             int idx=a==b?a:b==1?3:a==1?4:5;
             r.Bf[h][u]=dy(q.form[count][idx]);r.W[h][u]=dy(q.weight[count][idx]);
          }
       }
       count++;
    }
    assert(count==42);
    for(auto& r:all){
       Eight::Octets f;
       auto& local=cov.f[r.n];f.extra=&local;
       for(int i=0;i<3;i++){
          int v=r.v[i],e=r.e[i];
          r.a[i]-=(sum[v]-2*acosl(-1.L))/degree[v];
          chk(local.base[i],r.a[i]);chk(local.m[i],r.c[i]);
          for(int j=0;j<3;j++){
             chk(local.g[i][j],r.G[i][j]);chk(local.Bf[i][j],r.Bf[i][j]);chk(local.W[i][j],r.W[i][j]);
          }
          f.lam[i]=dy(w.lambda[v]);f.corr[i].set(w.opposite[e]);
          f.z[i].setup(Z[r.v[(i+1)%3]][r.v[(i+2)%3]],w.beta[e],r.sg[i],w.q[e],X[e][0],X[e][1]);
       }
       for(int run=0;run<2;run++){
          Eight::Box3 boxes[8];
          for(auto& b:boxes){
             for(int draw=0;;draw++){
                assert(draw<100000);
                for(int h=0;h<3;h++){
                   int e=r.e[h],q0=gen()%256;
                   double width=(X[e][1]-X[e][0])/1024.;
                   b.ix[h]=512;b.c[h]=X[e][0]/1024.+(q0+.5)*width/256.;
                   b.r[h]=run?width/512.:0.;
                }
                auto [x,y,z]=b.c;
                double d2=1.-x*x-y*y-z*z+2.*x*y*z;
                if(.3439*d2-1.3122*(1.-x)*(1.-y)*(1.-z)>.0005&&d2>.045)break;
             }
             b.dep=0;
          }
          vector<Eight::Box3> jobs;
          f.minok=1.e7;f.goal=-1.e6;f.tol=.000001;Eight::captured=false;
          assert(f.block(boxes,8,jobs));assert(jobs.empty()&&Eight::captured);
          for(int l=0;l<8;l++){
             for(int vertex=-1;vertex<(run?8:0);vertex++){
                TH t;
                for(int h=0;h<3;h++){
                   double off=(vertex<0?0.:((vertex>>h)&1?1.:-1.)*boxes[l].r[h]);
                   t[h]=Jet(boxes[l].c[h]+off,h);
                }
                auto value=r.value(t);
                if(vertex<0){chk(Eight::vcenter,l,value.x);comparisons++;}
                for(int h=0;h<3;h++){chk(Eight::vder[h],l,value.g[h]);comparisons++;}
                assert(value.x>=f.minok);
                tests++;
             }
          }
       }
    }
    records++;
 }
 assert(input.eof()&&records>0&&tests>0);
 cout<<"PASS records "<<records<<" faces "<<records*42<<" sampled points "<<tests<<" interval comparisons "<<comparisons<<endl;
}
