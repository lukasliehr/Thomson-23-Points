#include "iv.hpp"
#include <vector>
#include <cstdio>
using T=array<R,3>;using P=array<R,7>;
using L=long long;
constexpr int N=23,E=63,F=42,K=6,M=34;
constexpr int nr[K+1]={0,11,17,22,26,30,34};
constexpr double U=203.930190663;
const R aa=rat(3122,10000),bb=rat(808,1000),c2=rat(6561,10000);
const R ctr=rat(56,100),delta=rat(26,100),idelta=inv(delta);
R scaled(L x){assert(-1LL*(1LL<<48)<x&&x<(1LL<<48));return x*0x1p-36;}
struct Entry{R p,dp,q,dq;};
struct Fun {
 P coeff{},H{};
 struct Item{Entry v;bool known=false;};
 vector<Item> cache;
 void init(const R *z,const R *q,const R *b){
   coeff={};H={};
   P A{},B{},X{},Y{};A[0]=1;B[0]=ctr;B[1]=delta;X[0]=1;Y[1]=1;
   for(int k=1;k<=K;k++){
     for(int i=0;i<=k;i++)coeff[i]+=b[k-1]*Y[i]-z[k-1]*B[i];
     if(k==K)break;
     P D{},W{};
     for(int i=0;i<=k+1;i++){
       D[i]=((2*k+1)*(B[i]*ctr+(i?B[i-1]*delta:R()))-k*A[i])/(k+1);
       W[i]=2*(i?Y[i-1]:R())-X[i];
     }
     A=B;B=D;X=Y;Y=W;
   }
   for(int i=0;i<6;i++)H[i]=q[i];
 }
 // p(c), p'([l,h]) by Taylor at c, q(c), q'([l,h]).
 Entry eval(R s,bool edge) const {
   R x=s.mid(),X=(x-ctr)*idelta,Y=(s-ctr)*idelta;
   R v=coeff[6],g,h;
   for(int i=5;i>=0;i--){g=g*X+v;v=v*X+coeff[i];}
   // Enclose the second derivative on the whole panel directly.
   h=30*coeff[6];
   for(int i=5;i>=2;i--)h=h*Y+(i*(i-1))*coeff[i];
   R a=inv(2-2*x),d=root(a);
   // Half the pair potential. Third order Taylor for the derivative.
   v+=.5*d;
   R xx=s-x;
   R der=g*idelta+.5*d*a;
   R d2=1.5*d*sq(a)+h*sq(idelta);
   R a1=inv(2-2*s);
   der+=xx*(d2+xx*(3.75*root(a1)*sq(a1)*a1));
   if(!edge)return {2*v,2*der,R(),R()};
   static const R knots[]={bb,bb,rat(47,100),rat(51,100),rat(56,100),rat(63,100)};
   static const auto invden=[](){P y{};for(int i=0;i<6;i++)y[i]=inv(knots[i]-aa);return y;}();
   R q,dq;
   for(int j=0;j<6;j++){
      if(s.l>=knots[j].h)continue;
      R t=pos(knots[j]-x)*invden[j],T=pos(knots[j]-s)*invden[j];
      q+=H[j]*(j==1?sq(sq(t)):sq(t));
      dq-=H[j]*invden[j]*(j==1?4*sq(T)*T:2*T);
   }
   return {v,der,q,dq};
 }
 Entry at(R s,int pos){
   if(pos>=4096)return eval(s,true);
   if(cache.empty())cache.resize(4096);
   Item& a=cache[pos];
   if(!a.known){a.known=true;a.v=eval(s,true);}
   return a.v;
 }
};
struct Face {
 T lambda{};Fun fun[3];R fixed; T A{},B{},C{}; bool correction=false; T mu{},theta{}; R form[3][6]{}; bool cov=false;
 long long count=0;double target,slack;
 long long cap;
 // A rank-one supporting plane of the altitude constraint.
 double plane(T const& w,T const& ds,T const& half,T const& grad,R base,int axis) {
   int j=(axis+1)%3,k=(axis+2)%3;
   double d=1-.6561,a=w[axis].mid()-.6561,b=w[j].mid()-.6561,c=w[k].mid()-.6561;
   T v;
   v[axis]=d*d-a*a;v[j]=a*b-d*c;v[k]=a*c-d*b;
   T h;
   R t=(1-c2)*(sq(v[0])+sq(v[1])+sq(v[2]));
   for(int i=0;i<3;i++){h[i]=2*v[(i+1)%3]*v[(i+2)%3];t+=h[i]*(ds[i]-c2);}
   double maxsupport=t.h;
   for(int i=0;i<3;i++)maxsupport=upadd(maxsupport,(h[i]*half[i]).h);
   if(maxsupport<0)return 1.e20;
   double best=-INFINITY;
   for(int p=0;p<3;p++){
     if(abs(h[p].mid())<1.e-10)continue;
     double z=grad[p].mid()/h[p].mid();
     if(!(z>0 && z<1.e6))continue;
     R y=base-z*t;
     for(int i=0;i<3;i++)y+=(grad[i]-z*h[i])*half[i];
     best=max(best,y.l);
   }
   return best;
 }
 void visit(const T& t,const array<int,3>& ids,int depth){
    ++count;
    if(count>cap){target=-1.e10;return;}
    T c,h,d;
    for(int i=0;i<3;i++) {c[i]=t[i].mid();h[i]=t[i]-c[i];d[i]=t[(i+1)%3]*t[(i+2)%3]-t[i];}
    R dc=1+2*c[0]*c[1]*c[2]-sq(c[0])-sq(c[1])-sq(c[2]);
    R gr=dc;
    // Exact symmetric determinant expansion about the center
    for(int i=0;i<3;i++) gr+=2*(c[(i+1)%3]*c[(i+2)%3]-c[i])*h[i]-sq(h[i])+2*c[i]*h[(i+1)%3]*h[(i+2)%3];
    gr+=2*h[0]*h[1]*h[2];
    R gap=(1-c2)*gr-2*c2*(1-t[0])*(1-t[1])*(1-t[2]);
    if(gap.h<0)return;
    int axis=0;
    for(int i=1;i<3;i++)if(h[i].mag()>h[axis].mag())axis=i;
    if(gr.l>0){
      R D=root(gr),D0=root(dc),invD=inv(D);
      Entry e[3];R Rmid,RR;
      T N0,Nu,Q;
      for(int i=0;i<3;i++){
         int j=(i+1)%3,k=(i+2)%3;
         N0[i]=1+c[i]-c[j]-c[k];Nu[i]=1+t[i]-t[j]-t[k];
         e[i]=fun[i].at(t[i],ids[i]);
         Rmid+=e[i].q*N0[i];Q[i]=e[i].q+e[i].dq*h[i];
         RR+=Q[i]*Nu[i];
      }
      T grad;
      double priority=0;
      for(int i=0;i<3;i++){
        int j=(i+1)%3,k=(i+2)%3;
        R a=-lambda[i]*Nu[i]/(1+t[i])+((lambda[j]-lambda[i])*(-d[k])+(lambda[k]-lambda[i])*(-d[j]))/(1-sq(t[i]));
        R r=Q[i]-Q[j]-Q[k]+Nu[i]*e[i].dq;
        grad[i]=e[i].dp+(a-r+RR*d[i]/gr)*invD;
        double w=(.05+min(5.,grad[i].h-grad[i].l))*h[i].mag();
        if(w>priority){priority=w;axis=i;}
      }
      R value=fixed+lambda[0]*(PI+2*atanR(D0/(1+c[0]+c[1]+c[2])))-Rmid/D0;
      for(int i=0;i<3;i++){
         value+=e[i].p;
         if(i)value+=(lambda[i]-lambda[0])*(PI/2-atanR((c[i]-c[(i+1)%3]*c[(i+2)%3])/D0));
      }
      if(correction){
         for(int i=0;i<3;i++){
           int j=(i+1)%3,k=(i+2)%3;
           R a=A[i],b=B[i],w=C[i];
           auto ramp=[](R x){return R(min(1.,max(0.,x.l)),min(1.,max(0.,x.h)));};
           auto slope=[&](R x){return ramp((rat(69,100)-x)*rat(25,6));};
           auto smooth=[&](R x){return ramp(sq(x)*(3-2*x));};
           R r=smooth(slope(c[i]));
           value+=r*(a*((c[j]+c[k])/root(2+2*c[i])-.75)-w*.5)
                 +(1-r)*b*(D0/root(1-sq(c[i]))-rat(3,5));
           R y=slope(t[i]),v=smooth(y),dv=-25*y*(1-y);
           R pinv=inv(root(2+2*t[i])),p=(t[j]+t[k])*pinv,h=D/root(1-sq(t[i]));
           grad[i]+=dv*(a*(p-.75)-w*.5-b*(h-rat(3,5)))-v*a*p/(2+2*t[i]);
           grad[j]+=v*a*pinv;grad[k]+=v*a*pinv;
           R r0=(1-v)*b*h;
           for(int q=0;q<3;q++)grad[q]+=r0*d[q]/gr;
           grad[i]+=r0*t[i]/(1-sq(t[i]));
         }
      }
      if(cov){
        // Wedge variables are a centered angle and the two centered radial products.
        for(int i=0;i<3;i++){
          int j=(i+1)%3,k=(i+2)%3;
          R* z=form[i];
          R y=PI/2-atanR((c[i]-c[j]*c[k])/D0)-theta[i];
          R x=c[j]-mu[j],a=c[k]-mu[k];
          value-=z[0]*sq(y)+z[1]*sq(x)+z[2]*sq(a)+2*(z[3]*x*a+z[4]*y*x+z[5]*y*a);
          T dy;
          dy[i]=-invD;dy[j]=-d[k]*invD/(1-sq(t[j]));dy[k]=-d[j]*invD/(1-sq(t[k]));
          R Y=y+dy[i]*h[i]+dy[j]*h[j]+dy[k]*h[k],X=t[j]-mu[j],A=t[k]-mu[k];
          R u=2*(z[0]*Y+z[4]*X+z[5]*A);
          for(int l=0;l<3;l++)grad[l]-=u*dy[l];
          grad[j]-=2*(z[1]*X+z[3]*A+z[4]*Y);
          grad[k]-=2*(z[2]*A+z[3]*X+z[5]*Y);
        }
      }
      double lower=value.l;
      for(int i=0;i<3;i++)lower=loadd(lower,(grad[i]*h[i]).l);
      assert(isfinite(lower));
      if(lower>=target)return;
      if(gap.l<=0){
          T w=c;
          for(int i=0;i<3;i++)w[i]=grad[i].mid()>0?t[i].l:t[i].h;
          int choose=0;
          for(int i=1;i<3;i++)if(abs(w[i].mid()-.6561)<abs(w[choose].mid()-.6561))choose=i;
          lower=max(lower,plane(w,c,h,grad,value,choose));if(lower>=target)return;
          lower=max(lower,plane(c,c,h,grad,value,choose));if(lower>=target)return;
      }
      if(depth>=66){target=min(target,lower);return;}
      // Lower the claimed threshold on a hard, nearly tangent panel.
      // This can only weaken the certificate. Previous panels remain valid.
#ifndef EXACT_STEPS
      if(count>85000&&depth>=43&&lower>=target-2.e-6){
        target=loadd(lower,-1.e-6);return;
      }
#endif
      if(gap.l>0&&value.l<target)target=loadd(value.l,-slack);
    }
    assert(depth<78);
    T s=t;auto a=ids;
    s[axis].h=c[axis].l;a[axis]=min(a[axis]*2,4096);
    visit(s,a,depth+1);
    s[axis].h=t[axis].h;s[axis].l=c[axis].l;a[axis]++;
    visit(s,a,depth+1);
 }
};
struct PairProof{
 Fun f;double target,slack;int count=0;R a,b,w;int side=0;
 void visit(R t,int depth){
   count++;
   Entry x=f.eval(t,false);
   if(side==1){
      x.p+=a*(1.5-root(2+2*R(t.mid())))+w;
      x.dp-=a/root(2+2*t);
   }else if(side==2){
      x.p+=b*(rat(6,5)-root(2-2*R(t.mid())));
      x.dp+=b/root(2-2*t);
   }
   R range=x.p+x.dp*(t-R(t.mid()));
   assert(isfinite(range.l));
   if(range.l>target)return;
   if(depth>20){target=min(target,range.l);return;}
   if(x.p.l<target)target=loadd(x.p.l,-slack);
   double c=t.mid();visit(R(t.l,c),depth+1);visit(R(c,t.h),depth+1);
 }
};
struct Base{int ij[253][2],f[F][3],e[F][3],sg[F][3],ed[E],rest[190];};
extern "C" double prove(Base const& b,const L* X,const L* caps,const L* floors,L* counts,double* amounts,L budget,int first,int last,const int *opp,int cov){
 sanity();
 const L *lambda=X+782,*Q=X+805,*B=X+1183;
 R total;
 array<R,6> Z[253]{};
 for(int i=0;i<782;i++)total-=sq(scaled(X[i]));
 for(int t=0;t<253;t++){
   int i=b.ij[t][0],j=b.ij[t][1];
   for(int k=0;k<K;k++)for(int l=nr[k];l<nr[k+1];l++)Z[t][k]+=scaled(X[l*N+i])*scaled(X[l*N+j]);
 }
 int deg[N]={};
 for(int i=0;i<E;i++)for(int j:b.ij[b.ed[i]])deg[j]++;
 R none[6]{};
 for(int i=0;i<190;i++){
   int r=b.rest[i];
   R t(rat(caps[r*2],1000000).l,rat(caps[r*2+1],1000000).h);
   PairProof p;
   p.f.init(Z[r].data(),none,none);
   p.target=scaled(floors[i]).l;p.slack=.00000003;
   if(opp && opp[i]>=0){
      int e=opp[i];assert(e<E&&t.l>-1);
      p.a=scaled(X[1561+3*e]);p.b=scaled(X[1562+3*e]);p.w=scaled(X[1563+3*e]);
      assert(p.a.l>=0&&p.b.l>=0);
      p.side=1;p.visit(t,0);
      p.side=2;p.visit(t,0);
   }else p.visit(t,0);
   counts[i]=p.count;amounts[i]=p.target;
   total+=p.target;
 }
 R mean[N]{};
 if(cov){
   assert(opp);
   for(int f=0;f<42;f++)for(int i=0;i<3;i++)
     mean[b.f[f][i]]+=scaled(X[1750+63+3*f+i]);
 }
 for(int z=first;z<last;z++){
   Face w;
   for(int i=0;i<3;i++){
     int e=b.e[z][i],v=b.f[z][i];w.lambda[i]=scaled(lambda[v]);
     R q[6],a[6];
     for(int j=0;j<6;j++){q[j]=scaled(Q[e*6+j]);assert(q[j].l>=0);a[j]=b.sg[z][i]*scaled(B[e*6+j]);}
     if(opp){
       w.correction=true;w.A[i]=scaled(X[1561+3*e]);w.B[i]=scaled(X[1562+3*e]);w.C[i]=scaled(X[1563+3*e]);
       assert(w.A[i].l>=0&&w.B[i].l>=0);
     }
     if(cov){
       w.cov=true;
       w.mu[i]=scaled(X[1750+e]);
       w.theta[i]=scaled(X[1750+63+3*z+i])+(2*PI-mean[v])/deg[v];
       for(int k=0;k<6;k++)w.form[i][k]=scaled(X[1750+63+126+6*(3*z+i)+k]);
     }
     w.fun[i].init(Z[b.ed[e]].data(),q,a);
     w.fixed-=w.lambda[i]*2*PI/deg[v];
   }
   w.target=scaled(floors[z+190]).l;w.slack=.00001;w.cap=budget;
   T domain;
   for(int i=0;i<3;i++){
     int p=b.ed[b.e[z][i]];
     domain[i]=R(rat(caps[p*2],1000000).l,rat(caps[p*2+1],1000000).h);
     assert(domain[i].l>=aa.l&&domain[i].h<=bb.h&&domain[i].l<=domain[i].h);
   }
   w.visit(domain,{1,1,1},0);
   counts[z+190]=w.count;amounts[z+190]=w.target;
   if(w.count>budget)return -1.e20;
   total+=w.target;
 }
 return total.l;
}
