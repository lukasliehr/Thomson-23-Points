#include <algorithm>
#include <cmath>
#include <cassert>
#include <array>
using namespace std;
constexpr int N=23,E=63,F=42,R=190,M=34,K=6,L=6,H=6,S=14+L+K+H,D=1+S*3;
constexpr int rk[]={0,11,17,22,26,30,34};
constexpr int offL=M*N,offQ=offL+N,offB=offQ+H*E,offW=offB+E*K,offC=offW+E*3,sz=offC+126*10;
struct Base {
 int ij[253][2],f[F][3],e[F][3],sg[F][3],ed[E],rest[R],opp[R];
};
template<int n>
inline double minimum(const double* V,const double* coeff,int len,double* g,double mu,double& exact) {
 double y[8192],mi=1e40;
 assert(len<=8192);
 for(int j=0;j<len;j++){
   double a=0;
   #pragma GCC ivdep
   for(int i=0;i<n;i++)a+=V[j*n+i]*coeff[i];
   y[j]=a;mi=min(mi,a);
 }
 exact+=mi;
 double dv=mi+mu;
 for(int k=0;k<12;k++){
   double p=-mu;int m=0;
   for(int j=0;j<len;j++){p+=max(0.,dv-y[j]);m+=dv>y[j];}
   if(abs(p)<mu*1.e-10)break;
   dv-=p/max(1,m);
 }
 double val=dv;
 for(int i=0;i<n;++i)g[i]=0;
 for(int j=0;j<len;++j){
   if(y[j]>=dv)continue;
   double a=(dv-y[j])/mu;val-=.5*a*a*mu;
   for(int i=0;i<n;++i)g[i]+=a*V[j*n+i];
 }
 return val;
}
extern "C" double evaluate(const Base& b,const double* x,double* g,const double* faces,const int* offsets,const double* pairs,int np,double mu,double* report){
 fill(g,g+sz,0.);
 double Z[253][K]={},G[253][K]={};
 double r=-203.930190663;
 for(int j=0;j<offL;j++){r-=x[j]*x[j];g[j]=-2*x[j];}
 for(int a=0;a<253;a++){
   int i=b.ij[a][0],j=b.ij[a][1];
   for(int k=0;k<K;k++)for(int l=rk[k];l<rk[k+1];l++)Z[a][k]+=x[l*N+i]*x[l*N+j];
 }
 double v=r;
 for(int t=0;t<R;t++){
   int a=b.rest[t];double w[4+K]={},p[4+K];int e=b.opp[t];
   w[0]=1;for(int k=0;k<K;k++)w[1+k]=Z[a][k];
   if(e>=0){
    for(int k=0;k<3;k++)w[7+k]=x[offW+e*3+k];
    v+=minimum<10>(pairs+t*np*20,w,np*2,p,mu,r);
    for(int k=0;k<3;k++)g[offW+e*3+k]+=p[7+k];
   }else v+=minimum<10>(pairs+t*np*20,w,np,p,mu,r);
   for(int k=0;k<K;k++)G[a][k]+=p[1+k];
 }
 for(int t=0;t<F;t++){
   double w[D]={1},p[D];
   for(int i=0;i<3;i++){
     double* q=w+1+i*S;int e=b.e[t][i];
     q[0]=x[offL+b.f[t][i]];
     for(int k=0;k<K;k++)q[1+k]=Z[b.ed[e]][k];
     for(int k=0;k<H;k++)q[1+K+k]=x[offQ+e*H+k];
     for(int k=0;k<10;k++)q[22+k]=x[offC+(3*t+i)*10+k];
     for(int k=0;k<3;k++)q[19+k]=x[offW+e*3+k];
     for(int k=0;k<L;k++)q[1+K+H+k]=x[offB+e*L+k]*b.sg[t][i];
   }
   v+=minimum<D>(faces+offsets[t]*D,w,offsets[t+1]-offsets[t],p,mu*2.,r);
   for(int i=0;i<3;i++){
     double* q=p+1+i*S;int e=b.e[t][i];
     g[offL+b.f[t][i]]+=q[0];
     for(int k=0;k<K;k++)G[b.ed[e]][k]+=q[1+k];
     for(int k=0;k<H;k++)g[offQ+e*H+k]+=q[1+K+k];
     for(int k=0;k<10;k++)g[offC+(3*t+i)*10+k]=q[22+k];
     for(int k=0;k<3;k++)g[offW+e*3+k]+=q[19+k];
     for(int k=0;k<L;k++)g[offB+e*L+k]+=q[1+K+H+k]*b.sg[t][i];
   }
 }
 for(int a=0;a<253;a++){
   int i=b.ij[a][0],j=b.ij[a][1];
   for(int k=0;k<K;k++)for(int l=rk[k];l<rk[k+1];l++){
     g[l*N+i]+=G[a][k]*x[l*N+j];g[l*N+j]+=G[a][k]*x[l*N+i];
   }
 }
 *report=r;
 return v;
}
