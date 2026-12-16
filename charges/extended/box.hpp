#pragma once
#include <cassert>
#include <cmath>
#include <algorithm>
#include <cstdint>
#include <cfenv>
#include <limits>
#include <cstdio>
#ifdef __FAST_MATH__
#error 'Compile the proof with strict binary64 arithmetic'
#endif
#ifdef NDEBUG
#error 'Enable assertions'
#endif
using namespace std;
using i64=int64_t;
struct B {
 double a,b;
 B():a(0),b(0){}
 B(double t):a(t),b(t){}
 B(double l,double h):a(l),b(h){}
};
inline double err(double x){return (fabs(x)+1.)*0x1p-50;}
inline double up(double x){return x+err(x);}
inline double dn(double x){return x-err(x);}
inline B roundout(double a,double b){return {dn(a),up(b)};}
inline B pad(double t){return roundout(t,t);}
inline double mag(B x){return max(-x.a,x.b);}
inline double lowabs(B x){return max(max(x.a,-x.b),0.);}
inline B operator+(B x,B y){return roundout(x.a+y.a,x.b+y.b);}
inline B operator-(B x,B y){return roundout(x.a-y.b,x.b-y.a);}
inline B operator-(B x){return B(-x.b,-x.a);}
inline B operator*(B x,double t){return t>=0?roundout(x.a*t,x.b*t):roundout(x.b*t,x.a*t);}
inline B operator*(double t,B x){return x*t;}
inline B operator*(B x,B y){
 double a=x.a*y.a,b=x.a*y.b,c=x.b*y.a,d=x.b*y.b;
 return roundout(min(min(a,b),min(c,d)),max(max(a,b),max(c,d)));
}
inline B inv(B x){assert(x.a>0);return roundout(1/x.b,1/x.a);}
inline B operator/(B x,B y){return x*inv(y);}
inline B operator/(B x,double t){assert(t>0);return roundout(x.a/t,x.b/t);}
inline B sq(B x){double t=mag(x),s=lowabs(x);return roundout(s*s,t*t);}
inline B root(B x){assert(x.a>=0);return roundout(sqrt(x.a),sqrt(x.b));}
inline B positive(B x){return {max(0.,x.a),max(0.,x.b)};}
inline bool finite(B x){return isfinite(x.a)&&isfinite(x.b)&&x.a<=x.b;}
const B pi{0x1.921fb54442d18p1,0x1.921fb54442d19p1};
inline B atansmall(B x){
 // Odd Taylor series, kept through degree 23. At |x|<=0.2
 // the omitted term is at most .2^25/25 < 2e-19.
 assert(mag(x)<.2);
 B s=sq(x),y=0;
 for(int k=11;k>=0;k--)y=pad((k%2?-1.:1.)/(2*k+1))+s*y;
 return x*y+B(-2e-19,2e-19);
}
inline B atanB(B x){
 int kind=x.a>1.?1:(x.b< -1.?-1:0);
 if(kind)x=inv(kind*x);
 int m=2;if(mag(x)>1.)m++;
 for(int i=0;i<m;i++)x=x/(1+root(1+sq(x)));
 B y=(1<<m)*atansmall(x);
 return kind?kind*(pi*.5-y):y;
}
constexpr int L=10;
struct Poly{
 B c[L+1];
 B at(B x,int d=0)const{
   B y=0;
   for(int i=L;i>=d;i--)y=y*x+c[i]*(d==2?i*(i-1):d==1?i:1);
   return y;
 }
};
struct Fun {
 // g(t) = (2-2t)^(-1/2)/2 + p(x), x=(t-mid)/rad.
 Poly p;
 B mid,rad,r1,r2,h[12];
 void init(const i64*z,const int*beta,int sign,const int*q){
   bool edge=bool(beta);
   mid=edge?B(56)/100:B(0);
   rad=edge?B(26)/100:B(1);
   r1=inv(rad);r2=sq(r1);
   Poly a,b,v,w;
   a.c[0]=1;b.c[0]=mid;b.c[1]=rad;
   v.c[0]=1;w.c[1]=1;
   for(int k=1;k<=L;k++){
     B f=k<=6?pad(ldexp(double(z[k-1]),-50)):B(0);
     B coef=edge?ldexp(double(beta[k-1]*sign),-28):0;
     for(int i=0;i<=k;i++)p.c[i]=p.c[i]-b.c[i]*f+w.c[i]*coef;
     if(k==L)break;
     Poly s,t;
     for(int i=0;i<=k+1;i++){
       s.c[i]=((2*k+1)*(mid*b.c[i]+(i?rad*b.c[i-1]:B(0)))-k*a.c[i])/(k+1);
       t.c[i]=(i?2*w.c[i-1]:B(0))-v.c[i];
     }
     a=b;b=s;v=w;w=t;
   }
   if(edge)for(int j=0;j<12;j++){assert(q[j]>=0);h[j]=ldexp(double(q[j]),-28);}
 }
 B val(B t)const{return .5*inv(root(2-2*t))+p.at((t-mid)*r1);}
 B first(B t)const{auto f=inv(root(2-2*t));return .5*sq(f)*f+r1*p.at((t-mid)*r1,1);}
 B second(B t)const{auto f=inv(root(2-2*t));return 1.5*sq(sq(f))*f+r2*p.at((t-mid)*r1,2);}
 B slope(B c,B t,B disp)const{
   return first(c)+second(t)*disp;
 }
 void hinge(B t,B &H,B &Hp,int offset=0)const{
    const static B knots[]={B(808)/1000,B(808)/1000,B(47)/100,B(51)/100,B(56)/100,B(63)/100};
    const static B ir[]={inv(knots[0]-B(3122)/10000),inv(knots[1]-B(3122)/10000),inv(knots[2]-B(3122)/10000),inv(knots[3]-B(3122)/10000),inv(knots[4]-B(3122)/10000),inv(knots[5]-B(3122)/10000)};
    H=0;Hp=0;
    for(int k=0;k<6;k++){
        if(h[k+offset].b==0)continue;
        B y=(knots[k]-t)*ir[k];
        if(k>=2)y=positive(y);
        B s=h[k+offset]*y;if(k==1)s=s*sq(y);
        H=H+s*y;
        Hp=Hp-(k==1?4:2)*s*ir[k];
    }
 }
};
