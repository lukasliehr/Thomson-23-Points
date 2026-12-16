#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
using namespace std;
using Z=int64_t;
constexpr int PREC=26;
constexpr Z R=Z(1)<<PREC;
struct I {
  Z l,h;
  I():l(0),h(0){}
  I(int n):l(n*R),h(n*R){}
  I(Z x,Z y):l(x),h(y){}
};
I milli(Z n){return I(R*n/1000,(R*n+999)/1000);}
I range(I p,I q){return {p.l,q.h};}
I operator+(I x,I y){return {x.l+y.l,x.h+y.h};}
I operator-(I x,I y){return {x.l-y.h,x.h-y.l};}
I operator*(I x,I y) {
  assert(x.l>=-44*R && x.h<=44*R && y.l>=-44*R && y.h<=44*R);
  Z a=x.l*y.l,b=x.h*y.h;
  if(x.l>=0&&y.l>=0)return {a>>PREC,(b+R-1)>>PREC};
  Z c=x.l*y.h,d=x.h*y.l;
  return {min(min(a,b),min(c,d))>>PREC,(max(max(a,b),max(c,d))+R-1)>>PREC};
}
I sq(I x){return {max<Z>(0,(x*x).l),(x*x).h};}
I divp(I x,I y){
  assert(x.l>=0&&y.l>0&&x.h<=20*R);
  return {x.l*R/y.h,(x.h*R+y.l-1)/y.l};
}
Z root(Z x){
  assert(x>=0&&x<=24*R);
  Z v=Z(sqrt(double(x*R)));
  while(v*v>x*R)--v;
  while((v+1)*(v+1)<=x*R)++v;
  return v;
}
I sqrtp(I x){return {root(max<Z>(0,x.l)),root(x.h)+1};}
const I B=milli(808),D=milli(530),L=I(3122*R/10000,3122*R/10000+1),M=I(3439*R/6561,3439*R/6561+1);
using Box=array<I,5>;
int mode; I cost,alpha;
long long visits=0;
int depth=0;
bool prune(Box a){
 I t=a[0],u=a[1],v=a[2],w=a[3],l=a[4];
 if(u.h<v.l)return true;
 I S=1-sq(t);
 I A=w-t*u, C=l-t*v;
 I K2=(1-sq(u))*S-sq(A),J2=(1-sq(v))*S-sq(C);
 if(K2.h<0||J2.h<0)return true;
 I K=sqrtp(K2),J=sqrtp(J2);
 I z=K*J;
 if((z+A*(v-t*l)-(B-u*l)*S).l>0||(z+C*(u-t*w)-(B-v*w)*S).l>0)return true;
 I ratio=u*l*S+A*(v-t*l)+z;
 ratio.l=max(ratio.l,(v*w*S+C*(u-t*w)+z).l);
 if(ratio.l>ratio.h)return true;
 I gap=(u+v-3*cost)*S+ratio;
 if(mode==1){
   I ref=(1-t)*(1+t-2*sq(B)),num=sq(2*B-1-t);
   Z mx=2*B.h;
   if(ratio.l>0)mx=min(mx,(5*cost-u-v-divp(I(ratio.l,ratio.l),S)).h);
   if(mx<(1+t).l)return true;
   I p( (1+t).l, mx);
   I T=1-sq(t)-sq(B)-sq(p-B)+2*t*B*(p-B);
   ref.l=max(ref.l,T.l);
   num.h=min(num.h,sq(p-1-t).h);
   return (sq(1+t-u-w)*ref-num*K2).l>0||(sq(1+t-v-l)*ref-num*J2).l>0;
 }
 // Same-side constraint via one tilt per endpoint
 I U=sqrtp(M*divp(1+u,1-u)-1);
 I V=sqrtp(M*divp(1+v,1-v)-1);
 I P=A+K*U,Q=C+J*V;
 if(P.h<=0||Q.h<=0)return true;
 P.l=max<Z>(0,P.l); Q.l=max<Z>(0,Q.l);
 if((S*((K-U*A)*Q+(J-V*C)*P)+alpha*gap*P*Q).l>0)return true;
 I H0=1+t;
 H0.l=max(H0.l,sqrtp(divp(S,M)).l);
 auto lower=[&](I uu,I ll,I aa,I cc,I kk,I jj,I pp) -> Z {
   Z h=H0.l;
   h=max(h,((1+uu)*S).l*R/pp.h);
   I d=(1-ll)*kk-(1-uu)*jj, n=cc*kk-aa*jj;
   if(d.h>0&&n.l>0)h=max(h,n.l*R/d.h);
   // H cannot exceed 4 since p>=.325 and s<=1.
   if(h>4*R||((I(h,4*R))*d-n).h<0)return 5*R;
   return h;
 };
 Z h=lower(u,l,A,v-t*l,K,J,P), g=lower(v,w,C,u-t*w,J,K,Q);
 if(h>4*R||g>4*R)return true;
 if((S*(((1-u)*I(h,h)-A)*J+((1-v)*I(g,g)-C)*K)+alpha*gap*K*J).l>0)return true;

 return false;
}
void recurse(Box a,int lev){
 ++visits;
 if(prune(a))return;
 depth=max(depth,lev);
 int axis=0;
 for(int k=1;k<5;k++)if((a[k].h-a[k].l)>(a[axis].h-a[axis].l))axis=k;
 auto w=a[axis];Z c=(w.l+w.h)/2;
 if(c<=w.l||c>=w.h||lev>116){
   printf("fail %lld %d",visits,lev);for(I x:a)printf(" [%.8f %.8f]",x.l/double(R),x.h/double(R));printf("\n");exit(2);
 }
 a[axis].h=c; recurse(a,lev+1);
 a[axis]=I(c,w.h);recurse(a,lev+1);
}
void check_case(int kind,int target,int mean,int multiplier) {
 mode=kind;cost=milli(mean);alpha=milli(multiplier);visits=0;depth=0;
 I Z=range(L,B);
 recurse(Box{range(milli(target),mode?milli(498):milli(193)),Z,Z,range(-1,D),range(-1,D)},0);
 printf("mode %d cycle mean <.%03d t>=.%03d pass nodes=%lld depth=%d\n",mode,mean,target,visits,depth);
}
int main() {
 check_case(0,105,783,2780);
 check_case(1,460,775,0);
}
