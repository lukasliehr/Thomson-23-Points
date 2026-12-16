#define SHARED
#define OPPOSITE
#include "verify.cpp"
#include <random>
#include <complex>
// Independent numerical cross-check only. Production verification does not use this.
using Real=long double;
using C=complex<Real>;
template<class T> T value(T x,const i64* zz,const int*beta,int sign){
  T c=Real(.5)/sqrt(T(2)-T(2)*x),w=(x-Real(.56L))/Real(.26L);
  T l0(1),l=x,e0(1),e=w;
  for(int m=1;m<=6;m++){
    c-=l*ldexpl(Real(zz[m-1]),-50);
    c+=e*ldexpl(Real(beta[m-1])*sign,-28);
    T nl=(T(2*m+1)*x*l-T(m)*l0)/T(m+1),ne=T(2)*w*e-e0;
    l0=l;l=nl;e0=e;e=ne;
  }
  return c;
}
template<class T> T physical(const T* t,const int* lam,i64 z[][6],int beta[][6],int q[][6],int opp[][3]){
  T D=sqrt(T(1)-t[0]*t[0]-t[1]*t[1]-t[2]*t[2]+T(2)*t[0]*t[1]*t[2]);
  T v(0);
  Real K[6]={.808L,.808L,.47L,.51L,.56L,.63L};
  for(int i=0;i<3;i++){
    T s=t[i],u=t[(i+1)%3],w=t[(i+2)%3];
    v+=value(s,z[i],beta[i],i==1?-1:1);
    T angle=T(acosl(-1.L)/2)-atan((s-u*w)/D);
    v+=(angle-T(acosl(-1.L)*23/63))*ldexpl(Real(lam[i]),-28);
    for(int j=0;j<6;j++){
      T y=(T(K[j])-s)/T(K[j]-.3122L);
      if(j>=2 && real(y)<0)y=T(0);
      T v1=y*y;
      if(j==1)v1*=y*y;
      v-=ldexpl(Real(q[i][j]),-28)*v1*(T(1)+s-u-w)/D;
    }
    T a=T(ldexpl(Real(opp[i][0]),-28)),b=T(ldexpl(Real(opp[i][1]),-28)),c=T(ldexpl(Real(opp[i][2]),-28));
    T r=(T(.69L)-s)*T(25)/T(6);
    if(real(r)<0)r=T(0);if(real(r)>1)r=T(1);
    r=r*r*(T(3)-T(2)*r);
    v+=r*(a*((u+w)/sqrt(T(2)+T(2)*s)-T(.75L))-c/T(2))+(T(1)-r)*b*(D/sqrt(T(1)-s*s)-T(.6L));
  }
  return v;
}
int main(){
 mt19937_64 gen(1657);
 long long n=0,m=0;
 for(int k=0;k<4;k++){
   Face f;i64 Z[3][6];int beta[3][6],q[3][6],opp[3][3],lam[3];
   for(int i=0;i<3;i++){
     for(int s=0;s<6;s++){
       Z[i][s]=i64(gen()%(1ull<<50))-(1ll<<49);
       q[i][s]=gen()%(1<<23);beta[i][s]=int(gen()%(1<<23))-(1<<22);
     }
     for(int s=0;s<3;s++)opp[i][s]=int(gen()%(1<<27))-(s==2?(1<<26):0);
     f.corr[i].set(opp[i]);f.z[i].setup(Z[i],beta[i],i==1?-1:1,q[i]);
     lam[i]=int(gen()%(1<<29))-(1<<28);f.lam[i]=ldexp(double(lam[i]),-28);
   }
   for(int j=0;j<4000;j++){
     array<double,3> c,r;
     for(int a=0;a<3;a++){
      c[a]=ldexp(double(1280+gen()%2028),-12);r[a]=(j%3==0)?0.:ldexp(1.,-13-gen()%10);
      B v=f.z[a].fun.val(c[a]),dv=f.z[a].fun.first(c[a]);
      C z=value(C(c[a],1.e-24L),Z[a],beta[a],a==1?-1:1);
      assert(real(z)>=v.a && real(z)<=v.b);
      assert(imag(z)/1.e-24L>=dv.a && imag(z)/1.e-24L<=dv.b);m++;
     }
     long double d=1.L-c[0]*c[0]-c[1]*c[1]-c[2]*c[2]+2.L*c[0]*c[1]*c[2];
     long double h=3.L-c[0]*c[0]-c[1]*c[1]-c[2]*c[2]+2.L*(c[0]*c[1]+c[1]*c[2]+c[0]*c[2]-c[0]-c[1]-c[2]);
     if(d-.6561L*h<.001L)continue;
     f.goal=-1.e6;f.minok=1.e7;f.cnt=0;f.tol=.00005;
     assert(f.eval({512,512,512},c,r,0));assert(f.minok<1.e7);
     for(int mask=0;mask<(r[0]==0?1:8);mask++){
       Real t[3];for(int i=0;i<3;i++)t[i]=c[i]+r[i]*((mask>>i)&1?1:-1);
       Real val=physical(t,lam,Z,beta,q,opp);
       assert(f.minok<=val);n++;
     }
   }
 }
 cout<<"Cross-check passed, "<<m<<" pair values and derivatives, "<<n<<" feasible-center face samples including opposite terms"<<endl;
}
