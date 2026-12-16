// Independent numerical regression. Mathematical acceptance uses the interval checker itself.
#define SHARED
#include "stream.cpp"
#include <random>
#include <iomanip>
using LD=long double;
using Triple=array<LD,3>;
struct Reference{
 i64 z[3][6];int H[3][12],b[3][10],opp[3][3],lam[3];
 LD value(Triple t){
    LD D=sqrtl(1+2*t[0]*t[1]*t[2]-t[0]*t[0]-t[1]*t[1]-t[2]*t[2]);
    LD s=0;static const LD knot[]={.808L,.808L,.47L,.51L,.56L,.63L};
    for(int k=0;k<3;k++){
       LD x=t[k],y=t[(k+1)%3],w=t[(k+2)%3];
       LD alpha=atan2l(D,x-y*w),J=(1+x-y-w)/D;
       LD f=.5L/sqrtl(2-2*x)+ldexpl(lam[k],-28)*(alpha-23*acosl(-1.L)/63);
       LD a=1,u=x,h=(x-.56L)/.26L;
       for(int l=1;l<=6;l++){f-=ldexpl(z[k][l-1],-50)*u;LD v=((2*l+1)*x*u-l*a)/(l+1);a=u;u=v;}
       for(int l=1;l<=10;l++)f+=(k==1?-1:1)*ldexpl(b[k][l-1],-28)*cosl(l*acosl(h));
       for(int j=0;j<12;j++){
          int q=j%6;LD v=(knot[q]-x)/(knot[q]-.3122L);
          if(q>=2)v=max(0.L,v);
          f-=ldexpl(H[k][j],-28)*powl(v,q==1?4:2)*J/(j>=6?1+10*abs(J):1);
       }
       LD A=ldexpl(opp[k][0],-28),B=ldexpl(opp[k][1],-28),C=ldexpl(opp[k][2],-28);
       LD v=clamp((.69L-x)/.24L,0.L,1.L);v=v*v*(3-2*v);
       f+=v*(A*((y+w)/sqrtl(2+2*x)-.75L)-C/2)+(1-v)*B*(D/sqrtl(1-x*x)-.6L);
       s+=f;
    }
    return s;
 }
};
int main(){
 assert(fegetround()==FE_TONEAREST&&(_mm_getcsr()&0x8040)==0);
 mt19937_64 gen(46576);
 using namespace Eight;
 size_t count=0,pairs=0;
 for(int k=0;k<8;k++){
    Octets f;Reference R;
    for(int i=0;i<3;i++){
       for(auto& q:R.H[i])q=int(gen()%(1<<25));
       for(auto& q:R.z[i])q=i64(gen()%(1ull<<50))-(1ll<<49);
       for(auto& q:R.b[i])q=int(gen()%(1<<22))-(1<<21);
       for(int j=0;j<3;j++)R.opp[i][j]=int(gen()%(1<<27))-(j==2?(1<<26):0);
       R.lam[i]=int(gen()%(1<<29))-(1<<28);
       f.corr[i].set(R.opp[i]);f.lam[i]=ldexp(double(R.lam[i]),-28);
       f.z[i].setup(R.z[i],R.b[i],i==1?-1:1,R.H[i],319,828);
    }
    for(int s=0;s<1250;s++){
       Box3 row[8];bool same=s%3==0;
       for(int j=0;j<8;j++){
          auto& q=row[j];
          if(same&&j){q=row[0];continue;}
          while(true){
             for(int h=0;h<3;h++){
                q.ix[h]=512;q.c[h]=ldexp(double(1280+gen()%2028),-12);
                q.r[h]=(s%2==0?0.:ldexp(1.,-11-int(gen()%9)));
             }
             auto [x,y,z]=q.c;
             double d=1+2*x*y*z-x*x-y*y-z*z;
             if(.3439*d-1.3122*(1-x)*(1-y)*(1-z)>.002&&d>.01)break;
          }
          q.dep=0;
       }
       vector<Box3> jobs;f.minok=1.e10;f.goal=-1.e5;f.tol=.00001;
       assert(f.block(row,8,jobs)&&jobs.empty()&&f.minok<f.minok+1&&f.minok<1.e4);
       for(int j=0;j<(same?1:8);j++)
        for(int mask=0;mask<(row[j].r[0]==0?1:8);mask++){
           Triple t;
           for(int i=0;i<3;i++)t[i]=row[j].c[i]+(mask>>i&1?1:-1)*row[j].r[i];
           LD value=R.value(t);assert(isfinite(value)&&value>=f.minok);count++;
        }
       Z x,y;
       for(int j=0;j<8;j++){x[j]=(double(gen()%999999)-500000)/12345;y[j]=double(gen()%1000000+1)/10000;}
       V a(x),b(y),at=at8(a),m=a*b,div=a/b;
       for(int j=0;j<8;j++){
          LD u=x[j],v=y[j];
          assert(at.a[j]<=atanl(u)&&at.b[j]>=atanl(u));
          assert(m.a[j]<=u*v&&m.b[j]>=u*v);
          assert(div.a[j]<=u/v&&div.b[j]>=u/v);pairs++;
       }
    }
 }
 cout<<"PASS direct long-double face evaluations "<<count<<", product, quotient and arctangent checks "<<pairs<<endl;
}
