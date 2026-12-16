#define OPPOSITE 1
#include "box.hpp"
#include "metric.hpp"
#include <iostream>
#include <array>
#include <string>
#include <set>
#include <cstring>
#include <fstream>
#include <vector>
#include <ctime>
struct Shape{
 double c,h;B v,H,der,hp,atmid,hm,G,gp,gm;
};
struct Arc{
 Fun fun;
 vector<Shape> save;
 void setup(const i64* z,const int*b,int d,const int*q,int low,int high){
   fun.init(z,b,d,q);
   save.resize(512);
   save[1].c=(low+high)/2048.;save[1].h=(high-low)/2048.;
   for(int i=1;i<512;i++){
     auto &r=save[i]; double c=r.c,h=r.h;
     r.v={c-h,c+h};
     r.atmid=fun.val(c);
     r.der=fun.slope(c,r.v,{-h,h});
     B tmp;fun.hinge(c,r.hm,tmp);fun.hinge(r.v,r.H,r.hp);fun.hinge(c,r.gm,tmp,6);fun.hinge(r.v,r.G,r.gp,6);
     if(2*i<512){
       save[2*i].c=c-h/2;save[2*i+1].c=c+h/2;
       save[2*i].h=save[2*i+1].h=h/2;
     }
   }
 }
 Shape get(int id,double c,double h)const{
   if(id<512)return save[id];
   Shape s;s.c=c;s.h=h;s.v=B(c-h,c+h);
   s.atmid=fun.val(c); s.der=fun.slope(c,s.v,{-h,h});
   B tmp;fun.hinge(c,s.hm,tmp);fun.hinge(s.v,s.H,s.hp);fun.hinge(c,s.gm,tmp,6);fun.hinge(s.v,s.G,s.gp,6);
   return s;
 }
};
using Keys=array<int,3>;
#ifdef OPPOSITE
struct Opp {
 B a,b,z;
 void set(const int* p){
    assert(p[0]>=0&&p[1]>=0);
    a=ldexp(double(p[0]),-28);b=ldexp(double(p[1]),-28);z=ldexp(double(p[2]),-28);
 }
 bool active()const{return a.a||b.a||z.a;}
 static B clip(B x){return {clamp(x.a,0.,1.),clamp(x.b,0.,1.)};}
 static B slope(B x){return clip((B(69)/100-x)*25/6);}
 static B smooth(B u){return clip(sq(u)*(3-2*u));}
 void append(int i,B* m,B* t,B* dc,B D0,B D,B d,B& val,B* grad)const{
    if(!active())return;
    int j=(i+1)%3,k=(i+2)%3;
    B r=smooth(slope(m[i]));
    val=val+r*(a*((m[j]+m[k])/root(2+2*m[i])-.75)-z*.5)
           +(1-r)*b*(D0/root(1-sq(m[i]))-B(3)/5);
    B y=slope(t[i]),v=smooth(y),dv=-25*y*(1-y);
    B pinv=inv(root(2+2*t[i])),p=(t[j]+t[k])*pinv,h=D/root(1-sq(t[i]));
    grad[i]=grad[i]+dv*(a*(p-.75)-z*.5-b*(h-B(3)/5))-v*a*p/(2+2*t[i]);
    grad[j]=grad[j]+v*a*pinv;grad[k]=grad[k]+v*a*pinv;
    B r0=(1-v)*b*h;
    for(int q=0;q<3;q++)grad[q]=grad[q]+r0*dc[q]/d;
    grad[i]=grad[i]+r0*t[i]/(1-sq(t[i]));
 }
 B value(B x,int side)const{return side==1?a*(1.5-root(2+2*x))+z:b*(B(6)/5-root(2-2*x));}
 B deriv(B x,int side)const{return side==1?-a/root(2+2*x):b/root(2-2*x);}
};
#endif
struct Face{
 const CovLocal* extra=nullptr;
 Arc z[3];
#ifdef OPPOSITE
 Opp corr[3];
#endif
 double lam[3];
 B ref[3],mean;
 int cnt=0,limit=800000;
 double minok=1e9,goal,fail=0,tol;
 inline bool eval(const Keys &p,const array<double,3>& c,const array<double,3>& r,int dep){
   if(++cnt>limit||dep>72)return false;
   int axis=dep%3;
   B t[3],a[3],b[3],dc[3],dg[3],s[3];
   const static B k=B(6561)/10000;
   B d=1,g=0;
   for(int i=0;i<3;i++){t[i]=B(c[i]-r[i],c[i]+r[i]);s[i]=t[i]-k;}
   // det of the matrix with constant altitude removed
   const static B u=1-k;
   B v=u*(sq(u)-sq(s[0])-sq(s[1])-sq(s[2]))+2*s[0]*s[1]*s[2];
   if(v.b<0)return true;
   B m[3]={c[0],c[1],c[2]};
   d=1-sq(m[0])-sq(m[1])-sq(m[2])+2*m[0]*m[1]*m[2];
   B dm=d;
   B cm[3]={m[0]-k,m[1]-k,m[2]-k};
   g=u*(sq(u)-sq(cm[0])-sq(cm[1])-sq(cm[2]))+2*cm[0]*cm[1]*cm[2];
   double dr=0;
   for(int i=0;i<3;i++){
     int j=(i+1)%3,l=(i+2)%3;
     dc[i]=t[j]*t[l]-t[i];
     dg[i]=2*(s[j]*s[l]-u*s[i]);
     dr=up(dr+up(2*mag(dc[i])*r[i]));
   }
   if(up(g.b+up(up(mag(dg[0])*r[0])+up(up(mag(dg[1])*r[1])+up(mag(dg[2])*r[2]))))<0)return true;
   B D2=dm+B(-dr,dr);
   if(D2.a>.001){
     B D=root(D2),di=inv(D),D0=root(dm),di0=inv(D0);
     Shape h[3];B val=0,hs=0,J=0;
     for(int i=0;i<3;i++){
       int j=(i+1)%3,l=(i+2)%3;
       h[i]=z[i].get(p[i],c[i],r[i]);
       a[i]=1+t[i]-t[j]-t[l];b[i]=1+m[i]-m[j]-m[l];
       // d/dJ of H*J+G*J/(1+10 |J|) is H+G/(1+10 |J|)^2.
       B j0=b[i]*di0, ji=a[i]*di;
       B w0=inv(1+10*B(lowabs(j0),mag(j0)));
       B w=inv(1+10*B(lowabs(ji),mag(ji)));
       h[i].H=h[i].H+h[i].G*sq(w);
       h[i].hp=h[i].hp+h[i].gp*w;
       hs=hs+h[i].H;J=J+h[i].H*a[i];
       val=val+h[i].atmid-(h[i].hm+h[i].gm*w0)*j0;
       if (!finite(val) || !finite(J) || !finite(hs)) return false;
     }
     B omega=2*atanB(D0/(1+m[0]+m[1]+m[2]));
     val=val+lam[0]*(omega-4*pi/42);
     for(int i=1;i<3;i++)if(lam[i]!=lam[0]){
       int j=(i+1)%3,l=(i+2)%3;
       B alpha=pi*.5-atanB((m[i]-m[j]*m[l])*di0);
       val=val+(lam[i]-lam[0])*(alpha-23*pi/63);
     }
     B der[3];
     double best=-1e30,score=-1;
     for(int i=0;i<3;i++){
       int j=(i+1)%3,l=(i+2)%3;
       // Centered angular derivative and the derivative of the signed hinge sum
       B v=-lam[i]*a[i]/(1+t[i])+
         ((lam[j]-lam[i])*(t[l]-t[i]*t[j])+(lam[l]-lam[i])*(t[j]-t[i]*t[l]))/(1-sq(t[i]));
       der[i]=h[i].der+di*(v+hs-2*h[i].H-h[i].hp*a[i]+J*dc[i]/D2);
       if(!finite(der[i]))return false;
     }
#ifdef OPPOSITE
     for(int i=0;i<3;i++)corr[i].append(i,m,t,dc,D0,D,D2,val,der);
#endif
     if(extra)extra->charge(m,t,r,di0,di,val,der);
     if(!finite(val)||!finite(der[0])||!finite(der[1])||!finite(der[2]))return false;
     auto trial=[&](double mu){
       B x=val-mu*g;
       double loss=0,ws=0;int q=0;
       for(int i=0;i<3;i++){
         B t=der[i]-mu*dg[i];double m=up(r[i]*mag(t));
         loss=up(loss+m);
         double t1=m-.6*r[i]*lowabs(t);
         if(t1>ws){q=i;ws=t1;}
       }
       double lo=dn(x.a-loss);
       if(lo>best){best=lo;axis=q;}
     };
     trial(0.);
     if(best<=goal&&v.a<0){
       for(int i=0;i<3;i++){
         double h=dg[i].a+dg[i].b;
         if(fabs(h)<1.e-10)continue;
         double mu=(der[i].a+der[i].b)/h;
         if(mu>0&&mu<10)trial(mu);
       }
     }
     if(best>goal){minok=min(minok,best);return true;}
     // Pay a shortfall in full. An unattainable trial goal never proves anything.
     if((g.a>=0&&val.b-best<tol)||max({r[0],r[1],r[2]})<.05*tol) {
       goal=best-.15*tol;minok=min(minok,best);return true;
     }
   }
   int widest=int(max_element(r.begin(),r.end())-r.begin()); if(r[axis]*16<r[widest])axis=widest;
   if(p[axis]>(1<<28))return false;
   Keys pp=p;auto m1=c,h1=r;h1[axis]*=.5;
   pp[axis]*=2;m1[axis]-=h1[axis];
   if(!eval(pp,m1,h1,dep+1))return false;
   pp[axis]++;m1[axis]=c[axis]+h1[axis];return eval(pp,m1,h1,dep+1);
 }
 bool check(double target,double delta){
    tol=delta;
    cnt=0;minok=1.e9;goal=target;fail=0;
    return eval({1,1,1},{z[0].save[1].c,z[1].save[1].c,z[2].save[1].c},{z[0].save[1].h,z[1].save[1].h,z[2].save[1].h},0);
 }
};
struct PairMin {
  Fun f;
#ifdef OPPOSITE
  Opp corr; int side=0;
#endif
  B value(B t)const{
    B x=f.val(t);
#ifdef OPPOSITE
    if(side)x=x+.5*corr.value(t,side);
#endif
    return x;
  }
  double ub,lb;
  int visits;
  bool scan(double a,double b,int d){
    if(d>45||++visits>30000)return false;
    double m=a+.5*(b-a);
    B y=value(m);
    ub=min(ub,y.b);
    B D=f.slope(m,{a,b},{dn(a-m),up(b-m)});
#ifdef OPPOSITE
    if(side)D=D+.5*corr.deriv(B(a,b),side);
#endif
    if(!finite(D)||!finite(y))return false;
    if(D.a>0||D.b<0){
       B z=value(D.a>0?a:b);
       ub=min(ub,z.b);lb=min(lb,z.a);return finite(z);
    }
    double v=(y+D*B(dn(a-m),up(b-m))).a;
    if(v>=ub-1e-8){
       lb=min(lb,v);return isfinite(v);
    }
    return scan(a,m,d+1)&&scan(m,b,d+1);
  }
  double test(const i64*z,double lo,double hi,int& n){
     lb=ub=1e50;visits=0;
     f.init(z,nullptr,0,nullptr);
#ifdef OPPOSITE
     if(corr.active()){
        assert(lo>-1);
        side=1;assert(scan(lo,hi,0));
        side=2;
     }
#endif
     assert(scan(lo,hi,0)&&isfinite(lb)&&lb<1.e4);n+=visits;
     return lb;
  }
};
struct Cert{
 int32_t factor[6][24][23],lambda[23],q[63][12],beta[63][10],
#ifdef OPPOSITE
          opposite[63][3],
#endif
          goal[42];
};
#ifdef OPPOSITE
static_assert(sizeof(Cert)==4952*4);
#else
static_assert(sizeof(Cert)==4133*4);
#endif
inline int pop(unsigned a){return __builtin_popcount(a);}
struct Graph23 {
 unsigned adj[23]{};
 int ids[23][23]{};
 int m[23][23]{};
 int n=0;
 void read(string g){
    assert(g.size()==44&&g[0]==86);
    for(auto z:g)assert(63<=z&&z<=126);
    for(int j=0,k=0;j<23;j++)for(int i=0;i<j;i++,k++){
       if(((g[1+k/6]-63)>>(5-k%6))&1) {adj[i]|=1u<<j;adj[j]|=1u<<i;}
    }
    for(int i=0;i<23;i++){
       assert(4<=pop(adj[i])&&pop(adj[i])<=8);
       for(int j=i+1;j<23;j++){
          m[i][j]=m[j][i]=pop(adj[i]&adj[j]);
          if(adj[i]>>j&1){assert(m[i][j]==2);ids[i][j]=ids[j][i]=n++;}
       }
    }
    assert(n==63);
 }
 double upper(int i,int j)const{
    unsigned v=adj[i]&adj[j];
    if(v){
       for(unsigned r=v;r;r&=r-1)if(v&adj[__builtin_ctz(r)])return up(5264./10000);
       return up(.460);
    }
    int h=0;
    for(unsigned u=adj[i];u;u&=u-1)h+=pop(adj[__builtin_ctz(u)]&adj[j]);
    if(h>=2)return up(.105); if(h==1)return 0;
    unsigned b=adj[i]|(1u<<i);
    for(int l=2;l<=5;l++){
       for(unsigned r=b;r;r&=r-1)b|=adj[__builtin_ctz(r)];
       if(l==4&&((b>>j)&1))return up(-.259);
       if(l==5&&((b>>j)&1))return up(-.690);
    }
    return up(-.950);
 }
 static double lower(int m){
    B x=B(3122)/10000;
    return (2*m*sq(x)/(1+(m-1)*(B(808)/1000))-1).a;
 }
};
struct Verifier {
 const Covariance* added=nullptr;
 Cert w;
 i64 Z[23][23][6]{};
 bool verbose=false;
 int nodes=0,used=0,n1=0;
 double secs=0,margin=-1000,raw=-1000,gap=0;
 int axis[63][2];
 Verifier(){for(int i=0;i<63;i++){axis[i][0]=319;axis[i][1]=828;}}
 bool verify(const Graph23 &g, double ratio=.65){
    B total=0;
#ifdef OPPOSITE
    Opp chosen[23][23];
    for(int i=0;i<23;i++)for(int j=i+1;j<23;j++)if(g.adj[i]>>j&1){
       int e=g.ids[i][j];unsigned r=g.adj[i]&g.adj[j];assert(pop(r)==2);
       int a=__builtin_ctz(r),b=__builtin_ctz(r&(r-1));
       assert(a<b&&!(g.adj[a]>>b&1));
       const auto &coeff=w.opposite[e];
       if(coeff[0]||coeff[1]||coeff[2]){
         assert(!chosen[a][b].active());
         chosen[a][b].set(coeff);
       }
    }
#endif
    for(int l=0;l<6;l++){
       for(auto& row:w.factor[l]){
         for(auto x:row)assert(abs(i64(x))<(1ll<<26));
         for(int i=0;i<23;i++)for(int j=0;j<23;j++)Z[i][j][l]+=i64(row[i])*row[j];
       }
       for(int i=0;i<23;i++)total=total-pad(ldexp(double(Z[i][i][l]),-50));
    }
    for(int i=0;i<23;i++){
       auto t=ldexp(double(w.lambda[i]),-28);
       total=total-t*(2*pi-pop(g.adj[i])*23*pi/63);
       for(int j=i+1;j<23;j++)if(!(g.adj[i]>>j&1)){
          PairMin f;
#ifdef OPPOSITE
          f.corr=chosen[i][j];
#endif
          double low=Graph23::lower(g.m[i][j]),high=g.upper(i,j);
          unsigned common=g.adj[i]&g.adj[j];int cnt=pop(common);
          if(cnt){
            bool strong=true;
            B sum=0;
            for(unsigned r=common;r;r&=r-1){
               int k=__builtin_ctz(r);
               for(int p:{i,j})sum=sum+max(axis[g.ids[p][k]][0]/1024.,(B(3122)/10000).a);
               for(unsigned t=g.adj[k]&common;t;t&=t-1)
                 strong&=axis[g.ids[k][__builtin_ctz(t)]][0]*1000>=528*1024;
            }
            if(strong&&high>.5)high=up(.498);
            low=max(low,(sq(sum)/(2*cnt*(1+(cnt-1)*(B(808)/1000)))-1).a);
          }
          if(low>high)return false;
          total=total+B(2)*f.test(Z[i][j],low,high,n1);
       }
    }
    const B target=B(203930190663.)/1000000000;
    double trial=total.a-target.b;
    for(int i=0;i<42;i++)trial+=ldexp(double(w.goal[i]),-28);
    raw=trial;
    if(trial<=0)return false;
    double eps=trial/42;
    double tol=clamp(.06*eps,.0000002,.000020);
    int nf=0;int weights[63]={};
    for(int i=0;i<23;i++)for(int j=i+1;j<23;j++)if(g.adj[i]>>j&1)
     for(int k=j+1;k<23;k++)if(g.adj[i]&g.adj[j]&(1u<<k)){
       assert(nf<42);
       Face f;
       if(added)f.extra=&added->f[nf];
       int t[3]={i,j,k};
       for(int c=0;c<3;c++){
          int u=t[(c+1)%3],v=t[(c+2)%3];
          int e=g.ids[u][v];assert(e>=0&&e<63);
          int sign=(weights[e]++==0)?1:-1;
          for(int b:w.beta[e])assert(abs(i64(b))<(1ll<<30));
          f.lam[c]=ldexp(double(w.lambda[t[c]]),-28);
#ifdef OPPOSITE
          f.corr[c].set(w.opposite[e]);
#endif
          f.z[c].setup(Z[u][v],w.beta[e],sign,w.q[e],axis[e][0],axis[e][1]);
       }
       double ref=ldexp(double(w.goal[nf]),-28);
       bool ok=f.check(ref-ratio*eps,tol);
       nodes+=f.cnt;
       if(verbose)cout<<"face "<<nf<<" "<<ok<<" "<<f.cnt<<" delta "<<(f.minok-ref)<<" tol "<<tol<<endl;
       if(!ok||!isfinite(f.minok))return false;
       total=total+f.minok;
       gap+=ref-f.minok;nf++;
       if(gap>trial+3*eps && nf<42)return false;
    }
    assert(nf==42);
    for(int k:weights)assert(k==2);
    margin=dn(total.a-target.b);
    return finite(total)&&margin>0;
 }
};
extern "C" int check(const char *line, const void* input, double* out, double ratio, int verbose){
 assert(fegetround()==FE_TONEAREST&&numeric_limits<double>::is_iec559);
 Graph23 g;g.read(line);Verifier v;
 memcpy(&v.w,input,sizeof(Cert));v.verbose=verbose;
 bool ok=v.verify(g,ratio);
 out[0]=v.margin;out[1]=v.raw;out[2]=v.nodes;out[3]=v.n1;out[4]=v.gap;
 return ok;
}
extern "C" int onbox(const char*line,const void*input,double* out,const int*cuts){
 assert(fegetround()==FE_TONEAREST&&numeric_limits<double>::is_iec559);
 Graph23 g;g.read(line);Verifier v;
 memcpy(&v.w,input,sizeof(Cert));
 for(int i=0;i<63;i++){
    int a=cuts[2*i],b=cuts[2*i+1];assert(319<=a&&a<b&&b<=828);
    v.axis[i][0]=a;v.axis[i][1]=b;
 }
 bool ok=v.verify(g,.12);
 out[0]=v.margin;out[1]=v.raw;out[2]=v.nodes;out[3]=v.n1;out[4]=v.gap;
 return ok;
}
#ifndef SHARED
int main(int argc,char**argv){
 assert(argc>=3);
 ifstream f(argv[1]);assert(f);
 ifstream b(argv[2],ios::binary);assert(b);
 int n=0;int64_t cf=0,cp=0;
 double worst=1e9,t=clock();string s;
 while(getline(f,s)){
   Cert q;assert(b.read((char*)&q,sizeof q));double res[5]{};
   bool ok=check(s.c_str(),&q,res,.12,argc>3);
   cout<<n<<" "<<ok<<" "<<res[0]<<" "<<res[1]<<" "<<res[2]<<" "<<res[3]<<" "<<res[4]<<endl;
   assert(ok);worst=min(worst,res[0]);cf+=int(res[2]);cp+=int(res[3]);n++;
 }
 assert(n&&f.eof()&&b.peek()==EOF);
 cout<<"PASS "<<n<<" minimum gap "<<worst<<" boxes "<<cf<<" + "<<cp<<" CPU "<<(clock()-t)/double(CLOCKS_PER_SEC)<<endl;
}
#endif
extern "C" int checkcov(const char*line,const void*input,double* out,const int*cuts,const CovData* data){
 assert(fegetround()==FE_TONEAREST&&numeric_limits<double>::is_iec559);
 Graph23 g;g.read(line);Verifier v;
 memcpy(&v.w,input,sizeof(Cert));
 for(int i=0;i<63;i++){
    int a=cuts[2*i],b=cuts[2*i+1];assert(319<=a&&a<b&&b<=828);
    v.axis[i][0]=a;v.axis[i][1]=b;
 }
 Covariance c;
 if(!c.setup(g,*data))return -1;
 v.added=&c;
 bool ok=v.verify(g,.12);
 out[0]=v.margin;out[1]=v.raw;out[2]=v.nodes;out[3]=v.n1;out[4]=v.gap;
 return ok;
}
