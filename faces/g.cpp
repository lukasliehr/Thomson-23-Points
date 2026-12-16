#include <cmath>
#include <algorithm>
#include <array>
using std::array;
using V=array<double,3>;
static double dot(const V &x,const V &y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];}
static V operator+(const V&x,const V&y){return {x[0]+y[0],x[1]+y[1],x[2]+y[2]};}
static V operator-(const V&x,const V&y){return {x[0]-y[0],x[1]-y[1],x[2]-y[2]};}
static V operator*(double a,const V&x){return {a*x[0],a*x[1],a*x[2]};}
struct Matrix {
    V a[3]={{1,0,0},{0,1,0},{0,0,1}};
    V operator*(const V& x)const{return {dot(a[0],x),dot(a[1],x),dot(a[2],x)};}
    void update(double f, const V&x, const V&y){for(int i=0;i<3;i++)a[i]=a[i]+(f*x[i])*y;}
};
struct Eval{
 const double* p;
 double at(double u,double v,double t)const{
   int K=p[2],H=p[3],L=p[4]; double c=p[0],x=(2*u+1-c)/(1+c),y=(2*v+1-c)/(1+c),a[40]={1,x},b[40]={1,y};
   for(int i=2;i<=std::max(K,H);i++){a[i]=2*x*a[i-1]-a[i-2];b[i]=2*y*b[i-1]-b[i-2];}
   double R=1-u*u,S=1-v*v,w=t-u*v,r=1,s=1,q=1,qm=0;
   double f=1/sqrt(2-2*t),res=f-p[5];auto z=p+6;
   for(int i=0;i<H;i++)res+=*z++*f*f*f*((v-t*u)*a[i]+(u-t*v)*b[i]);
   double y0=1,y1=t;
   for(int i=1;i<=L;i++){res-=*z++*(2*y1+1./11);double yn=((2*i+1)*t*y1-i*y0)/(i+1);y0=y1;y1=yn;}
   for(int k=0;k<=K;k++){
    int n=K+1-k;
    for(int i=0;i<n;i++){
     double ua=0,ub=0;
     for(int j=0;j<n;j++){ua+=*z*a[j];ub+=*z*b[j];z++;}
     res-=a[i]*(r/22*ua+2*q*ub)+b[i]*s/22*ub;
    }
    double t1=(k?2:1)*w*q-R*S*qm;qm=q;q=t1;r*=R;s*=S;
   }
   return res;
 }
 double eval(const V &a,V& grad)const{
  V x={cos(a[0]),cos(a[1]),cos(a[2])};
  double val=at(x[0],x[1],x[2]);
  for(int i=0;i<3;i++){double t=x[i],h=2e-6;x[i]=t+h;double f=at(x[0],x[1],x[2]);x[i]=t-h;double g=at(x[0],x[1],x[2]);x[i]=t;grad[i]=-(f-g)/(2*h)*sin(a[i]);}
  return val;
 }
};
static V positive_direction(const Matrix&H,const V&g,const V&a,const V&lower,const V&upper){
    const V norms[10]={{1,0,0},{0,1,0},{0,0,1},{-1,0,0},{0,-1,0},{0,0,-1},{1,-1,-1},{-1,1,-1},{-1,-1,1},{1,1,1}};
    double rhs[10]={upper[0],upper[1],upper[2],-lower[0],-lower[1],-lower[2],0,0,0,2*M_PI};
    V d=-1*(H*g),hn[10]; double lam[10]={},inv[10];
    for(int i=0;i<10;i++){hn[i]=H*norms[i];inv[i]=1/dot(norms[i],hn[i]);rhs[i]-=dot(norms[i],a);}
    for(int k=0;k<32;k++){
        double err=0;
        for(int i=0;i<10;i++){
            double dx=std::max(-lam[i],(dot(norms[i],d)-rhs[i])*inv[i]);
            lam[i]+=dx;d=d-dx*hn[i];err=std::max(err,std::abs(dx));
        }
        if(err<1e-12)break;
    }
    for(int i=0;i<10;i++)if(dot(norms[i],d)>rhs[i]+1e-9)return {};
    return d;
}
extern "C" void gtest(const double* x,V* a,double* val,int n,int rounds){
 Eval e={x};
 for(int z=0;z<n;z++){
  V t=a[z],g,l={acos(x[0]),acos(x[0]),acos(x[1])},u={M_PI,M_PI,M_PI};
  if(rounds==0){val[z]=e.at(cos(t[0]),cos(t[1]),cos(t[2]));continue;}
  double f=e.eval(t,g);Matrix m;
        for(int it=0;it<rounds;it++){
            V d=positive_direction(m,g,t,l,u);
            if(dot(d,g)>-1e-18){m=Matrix();d=positive_direction(m,g,t,l,u);if(dot(d,g)>-1e-19)break;}
            V g2;
            double f2=e.eval(t+d,g2);
            for(int j=0;j<20&&f2>f+1e-4*dot(g,d);j++){
                d=.5*d;f2=e.eval(t+d,g2);
            }
            if(f2>=f)break;
            V y=g2-g;double sy=dot(d,y);
            if(sy>1e-20){
                if(it==0){
                    double s=sy/dot(y,y);
                    for(int i=0;i<3;i++)m.a[i][i]=std::clamp(s,1.,1.e4);
                }
                V hy=m*y;
                m.update((sy+dot(y,hy))/(sy*sy),d,d);
                m.update(-1/sy,hy,d);m.update(-1/sy,d,hy);
            }
            t=t+d;f=f2;g=g2;
        }
        a[z]=t;val[z]=f;
    }
}
