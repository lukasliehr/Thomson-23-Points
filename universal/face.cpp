#include "iv.hpp"
#include <iostream>
#include <vector>
#include <limits>
#include <map>
#include <tuple>
#include <iomanip>
#include <cfenv>
#include <ctime>
#ifdef NDEBUG
#error Enable assertions
#endif
#ifdef __FAST_MATH__
#error Need strict IEEE arithmetic
#endif
using namespace std;
using Tri=array<R,3>;using IDX=array<unsigned,3>;
struct S {
 R knot,denom,amount;int ramp;
};
struct Edge{R G,der;};
R ratio(long x){return R(double(x))/1.e12;}
R ab(R x){return {max(0.,max(x.l,-x.h)),x.mag()};}
double good(R x){assert(isfinite(x.l)&&isfinite(x.h)&&x.l<=x.h);return x.l;}
struct Envelope{
 vector<R> coeff,lam,off;
 R allowance,third;
 vector<S> hinge;
 vector<Edge> cached;vector<bool> known;
 void read(){
    int D,P,L;long y;
    assert(cin>>D>>P>>L>>y);
    assert(D>=1&&D<=32&&P>=1&&P<=5&&L>=0&&L<=150&&y>=1&&y<1000000000);
    allowance=ratio(y);cached.resize(1<<15);known.resize(1<<15);
    for(int k=1;k<=D;k++){
       assert(cin>>y);assert(y>=0&&y<2000000000000L);
       auto a=ratio(y);coeff.push_back(a);
       if(k>=3)third+=a*(k-2)*(k-1)*k*(k+1)*(k+2)*(k+3)/48;
    }
    for(int k=0;k<2*P;k++){assert(cin>>y);assert(abs(y)<(1L<<48));(k<P?lam:off).push_back(ratio(y));}
    for(int i=0;i<L;i++){
       int z,d;assert(cin>>z>>d>>y);assert(3122<z&&z<=8080&&0<=d&&d<=500&&0<=y&&y<(1L<<48));
       hinge.push_back({rat(z,10000),rat(10000,z-3122),ratio(y),d});
    }
 }
 Edge evaluate(R t){
    // G(c) and G'(t), c midpoint. Quadratic Taylor enclosure for G'.
    R c=t.mid(),h=t-c,p=inv(root(2-2*c)),q=inv(root(2-2*t));
    R g=p,d=p*sq(p),d2=3*p*sq(sq(p));
    R a=1,b=c,ap,bp=1,app,bpp;
    for(int k=1;k<=int(coeff.size());k++){
      auto x=coeff[k-1];
      g-=x*b;d-=x*bp;d2-=x*bpp;
      R r=((2*k+1)*c*b-k*a)/(k+1);
      R rp=((2*k+1)*(b+c*bp)-k*ap)/(k+1);
      R rpp=((2*k+1)*(2*bp+c*bpp)-k*app)/(k+1);
      a=b;b=r;ap=bp;bp=rp;app=bpp;bpp=rpp;
    }
    return {g*.5,(d+h*d2+sq(h)*.5*(15*q*sq(q)*sq(sq(q))+R(-third.h,third.h)))*.5};
 }
 Edge get(R s,unsigned id){
    if(id>=known.size())return evaluate(s);
    if(!known[id]){cached[id]=evaluate(s);known[id]=true;}
    return cached[id];
 }
 long nodes=0;
 bool visit(IDX col,Tri t,IDX id,int depth){
    if(++nodes>15000000||depth>90)return false;
    Tri c,h,dc;
    for(int i=0;i<3;i++){
       if(i&&col[i-1]==col[i]&&t[i].h<t[i-1].l)return true;
       c[i]=t[i].mid();h[i]=t[i]-c[i];dc[i]=t[(i+1)%3]*t[(i+2)%3]-t[i];
    }
    const static R k=rat(6561,10000);
    R D0=1-sq(c[0])-sq(c[1])-sq(c[2])+2*c[0]*c[1]*c[2];
    R D=D0;
    for(int i=0;i<3;i++)D+=2*h[i]*dc[i];
    R g=(1-k)*D0-2*k*(1-c[0])*(1-c[1])*(1-c[2]);
    Tri dg;
    R box=g;
    for(int i=0;i<3;i++){
       int j=(i+1)%3,l=(i+2)%3;
       dg[i]=2*((1-k)*dc[i]+k*(1-t[j])*(1-t[l]));
       box+=dg[i]*h[i];
    }
    if(box.h<0)return true;
    int axis=0;
    for(int i=1;i<3;i++)if(h[i].mag()>h[axis].mag())axis=i;
    int widest=axis;
    if(D.l>.0001){
      R z=root(D0),di=inv(root(D)),zi=inv(z);
      R v=allowance;Tri grad;
      for(int i=0;i<3;i++){
        int j=(i+1)%3,l=(i+2)%3;
        R a=PI/2-atanR((c[i]-c[j]*c[l])*zi);
        Edge e=get(t[i],id[i]);auto w=lam[col[i]];
        v+=e.G+w*a-off[col[i]];
        grad[i]=e.der+di*(-w*(1+t[i]-t[j]-t[l])/(1+t[i])
          +((lam[col[j]]-w)*(-dc[l])+(lam[col[l]]-w)*(-dc[j]))/(1-sq(t[i])));
      }
      for(int i=0;i<3;i++){
        int j=(i+1)%3,l=(i+2)%3;
        R a=1+t[i]-t[j]-t[l];
        R J=a*di,Jc=(1+c[i]-c[j]-c[l])*zi;
        R w=0,u=0;
        for(auto q:hinge)if(t[i].l<q.knot.h){
          R m=pos(q.knot-c[i])*q.denom,b=pos(q.knot-t[i])*q.denom;
          R e=inv(1+q.ramp*ab(J));
          v-=q.amount*sq(m)*Jc/(1+q.ramp*ab(Jc));
          w+=q.amount*sq(b)*sq(e);
          u+=2*q.denom*q.amount*b*J*e;
        }
        for(int p=0;p<3;p++)grad[p]-=w*di*(R(p==i?1.:-1.)-a*dc[p]/D);
        grad[i]+=u;
      }
      double best=-1.e80;
      auto bound=[&](double mu){
         R x=v-mu*g;double score=0;int q=0;
         for(int i=0;i<3;i++){
            R y=(grad[i]-mu*dg[i])*h[i];x+=y;
            if(y.mag()>score){score=y.mag();q=i;}
         }
         if(good(x)>best){best=x.l;axis=q;}
      };
      bound(0.);
      if(best>0)return true;
      if(box.l<0)for(int i=0;i<3;i++){
         double a=dg[i].mid();if(abs(a)<1.e-10)continue;
         double mu=grad[i].mid()/a;
         if(mu>0&&mu<100.)bound(mu);
         if(best>0)return true;
      }
      if(g.l>0&&v.h<0){
        cerr<<"negative at "<<setprecision(14)<<c[0].l<<" "<<c[1].l<<" "<<c[2].l<<" value "<<v.h<<endl;return false;
      }
    }
    if(h[axis].mag()*8<h[widest].mag())axis=widest;
    auto u=t;auto b=id;
    b[axis]=min(b[axis],unsigned(1<<15))*2;
    u[axis].h=c[axis].l;
    if(!visit(col,u,b,depth+1))return false;
    b[axis]++;
    t[axis].l=c[axis].l;
    return visit(col,t,b,depth+1);
 }
};
int main(){
 sanity();assert(fegetround()==FE_TONEAREST);
 Envelope z;z.read();auto n=z.lam.size();
 R s(rat(3122,10000).l,rat(808,1000).h);
 long total=0;auto t0=clock();
 for(unsigned i=0;i<n;i++)for(unsigned j=i;j<n;j++)for(unsigned k=j;k<n;k++){
   z.nodes=0;assert(z.visit({i,j,k},{s,s,s},{1,1,1},0));total+=z.nodes;
   cout<<"face "<<i<<j<<k<<" passed "<<z.nodes<<endl;
 }
 cout<<"PASS boxes "<<total<<" CPU "<<(clock()-t0)/double(CLOCKS_PER_SEC)<<endl;
}
