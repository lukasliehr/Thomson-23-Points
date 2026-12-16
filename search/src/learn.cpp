#include <cassert>
#include <algorithm>
#include <cmath>
#include <immintrin.h>
#include <array>
using namespace std;
constexpr int N=23,E=63,NT=42,R=190,M=55,K=6,L=10,H=12,S=4+L+K+H,D=1+S*3+21;
constexpr int rk[]={0,19,29,36,43,49,55};
constexpr int offL=M*N,offQ=offL+N,offB=offQ+H*E,offW=offB+E*L,offV=offW+E*3,sz=offV+21*NT;
struct Base { int ij[253][2],f[NT][3],e[NT][3],sg[NT][3],ed[E],rest[R],opp[R];};
struct alignas(64) Vec{
 double z[24]{};
};
using vf=__m512d;
inline vf load(const double *x){return _mm512_loadu_pd(x);}
inline vf broad(double a){return _mm512_set1_pd(a);}
inline void save(double* p,vf a){_mm512_storeu_pd(p,a);}
template<int n>
inline double minimum(const double* V,const double* coeff,int len,double* g,double mu,double& exact) {
 alignas(64) double y[256];assert(len%8==0&&len<=256);
 vf mn=broad(1.e60);vf val[32];
 for(int j=0;j<len/8;j++)val[j]=load(V+j*8);
 for(int k=1;k<n;k++){
   vf z=broad(coeff[k]);
   for(int j=0;j<len/8;j++)val[j]=_mm512_fmadd_pd(z,load(V+k*len+j*8),val[j]);
 }
 for(int j=0;j<len/8;j++){mn=_mm512_min_pd(mn,val[j]);save(y+j*8,val[j]);}
 double mi=_mm512_reduce_min_pd(mn);exact+=mi;
 double dv=mi+mu;
 for(int k=0;k<8;k++){
   vf dp=broad(0.),a=broad(dv);int m=0;
   for(int j=0;j<len/8;j++){vf b=a-val[j];m+=__builtin_popcount(_mm512_cmp_pd_mask(b,broad(0.),_CMP_GT_OQ));dp+=_mm512_max_pd(b,broad(0.));}
   double p=_mm512_reduce_add_pd(dp)-mu;
   if(abs(p)<mu*1.e-9)break;
   dv-=p/max(1,m);
 }
 double result=dv;
 for(int i=0;i<n;++i)g[i]=0.;
 for(int j=0;j<len;++j){
   if(y[j]>=dv)continue;
   double a=(dv-y[j])/mu;result-=.5*a*a*mu;
   for(int i=1;i<n;++i)g[i]+=a*V[j+i*len];
 }
 return result;
}
extern "C" double evaluate(const Base& b,const double* x,double* g,const double* faces,int nf,const double* pairs,int np,double mu,double* report){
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
    v+=minimum<10>(pairs+t*np*10,w,np,p,mu,r);
    for(int k=0;k<3;k++)g[offW+e*3+k]+=p[7+k];
   }else v+=minimum<7>(pairs+t*np*10,w,np,p,mu,r);
   for(int k=0;k<K;k++)G[a][k]+=p[1+k];
 }
 for(int t=0;t<NT;t++){
   double w[D]={1},p[D];
   for(int i=0;i<3;i++){
     double* q=w+1+i*S;int e=b.e[t][i];
     q[0]=x[offL+b.f[t][i]];
     for(int k=0;k<K;k++)q[1+k]=Z[b.ed[e]][k];
     for(int k=0;k<H;k++)q[1+K+k]=x[offQ+e*H+k];
     for(int k=0;k<3;k++)q[29+k]=x[offW+e*3+k];
     for(int k=0;k<L;k++)q[1+K+H+k]=x[offB+e*L+k]*b.sg[t][i];
   }
   for(int j=0;j<21;j++) w[97+j]=x[offV+t*21+j];
   v+=minimum<D>(faces+t*nf*D,w,nf,p,mu*2.,r);
   for(int j=0;j<21;j++) g[offV+t*21+j]=p[97+j];
   for(int i=0;i<3;i++){
     double* q=p+1+i*S;int e=b.e[t][i];
     g[offL+b.f[t][i]]+=q[0];
     for(int k=0;k<K;k++)G[b.ed[e]][k]+=q[1+k];
     for(int k=0;k<H;k++)g[offQ+e*H+k]+=q[1+K+k];
     for(int k=0;k<3;k++)g[offW+e*3+k]+=q[29+k];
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
