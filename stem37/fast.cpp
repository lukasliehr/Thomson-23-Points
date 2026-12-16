// Proposal accelerator. Accepted rows are always verified by the published verifier.
#include "src/learn.cpp"
#include <cstring>
extern "C" void dposv_(const char*,int*,int*,double*,int*,double*,int*,int*);
extern "C" void dsyevd_(const char*,const char*,int*,double*,int*,double*,double*,int*,int*,int*,int*);
namespace smooth {
constexpr int dim=offV+1008;
constexpr int aa[6]={0,1,2,0,1,0},bb[6]={0,1,2,1,2,2};
struct H33 {
 double m[3][3]{};
 double* operator[](int i){return m[i];}
 const double* operator[](int i)const{return m[i];}
 static H33 read(const double* u){ H33 x; memcpy(&x,u,9*8); return x; }
 static H33 sym(const double* u){
    H33 x;
    for(int k=0;k<6;k++)x[aa[k]][bb[k]]=x[bb[k]][aa[k]]=k<3?u[k]:.5*u[k];return x;
 }
 H33 T()const{ H33 x;for(int i=0;i<3;i++)for(int j=0;j<3;j++)x[i][j]=m[j][i];return x;}
 H33 inv()const{
    H33 x;
    x[0][0]=m[1][1]*m[2][2]-m[1][2]*m[2][1];
    x[1][1]=m[0][0]*m[2][2]-m[0][2]*m[2][0];
    x[2][2]=m[0][0]*m[1][1]-m[0][1]*m[1][0];
    x[0][1]=x[1][0]=m[0][2]*m[2][1]-m[0][1]*m[2][2];
    x[0][2]=x[2][0]=m[1][2]*m[0][1]-m[0][2]*m[1][1];
    x[1][2]=x[2][1]=m[0][2]*m[1][0]-m[1][2]*m[0][0];
    double r=1./(m[0][0]*x[0][0]+m[0][1]*x[1][0]+m[0][2]*x[2][0]);
    for(auto& row:x.m)for(auto& z:row)z*=r;return x;
 }
};
inline H33 operator*(const H33& x,const H33& y){
 H33 z;
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)
   z[i][j]=x[i][0]*y[0][j]+x[i][1]*y[1][j]+x[i][2]*y[2][j];
 return z;
}
inline H33 operator*(double t,H33 x){for(auto& row:x.m)for(auto& v:row)v*=t;return x;}
inline H33 operator+(H33 x,const H33& y){for(int i=0;i<3;i++)for(int j=0;j<3;j++)x[i][j]+=y[i][j];return x;}
}
using namespace smooth;
// x = reduced labelled factors and face transfers, then 42 factors L, 42 symmetric B, 42 shifts h.
// v = same first block, then the 21 coefficients per face in the existing objective.
extern "C" double opt_eval(const Base& b,const double* x,double* g,const double* faces,int nf,
        const double* pairs,int np,double mu0,double temp,const double* jac,double* trace){
    double v[sz],gv[sz];
    memcpy(v,x,offV*8);
    H33 W[NT],Wi[NT],L0[NT],h[NT];
    double A[E][N]{},K0[E][N]{},S0[N][N]{},Q[E][E]{};
    for(int f=0;f<NT;f++){
        auto nodes=b.f[f],slots=b.e[f];
        L0[f]=H33::read(x+offV+9*f);
        h[f]=H33::read(x+offV+630+9*f);
        W[f]=L0[f]*L0[f].T();
        for(int i=0;i<3;i++)W[f][i][i]+=.0001;
        Wi[f]=W[f].inv();
        auto WH=W[f]*h[f];
        auto hh=2.*(h[f].T()*WH);
        auto u=v+offV+21*f;
        for(int j=0;j<6;j++){
            int i=aa[j],k=bb[j];double z=x[offV+378+6*f+j];
            Q[slots[i]][slots[k]]+=z;
            if(i!=k)Q[slots[k]][slots[i]]+=z;
            u[j]=W[f][i][k];u[6+j]=hh[i][k]+z;
        }
        memcpy(u+12,&WH,9*8);
        for(int i=0;i<3;i++)for(int k=0;k<3;k++){
            S0[nodes[i]][nodes[k]]+=Wi[f][i][k];
            A[slots[k]][nodes[i]]+=jac[9*f+3*i+k]+h[f][i][k];
        }
    }
    memcpy(K0,A,sizeof A);
    int nn=N,ne=E,info;
    dposv_("L",&nn,&ne,&S0[0][0],&nn,&K0[0][0],&nn,&info);
    assert(!info);
    for(int i=0;i<E;i++)for(int j=i;j<E;j++){
        double d=0.;for(int k=0;k<N;k++)d+=A[i][k]*K0[j][k];
        Q[i][j]+=2*d;Q[j][i]=Q[i][j];
    }
    double ev[E],work[12000];int iw[1100],nw=12000,ni=1100;
    dsyevd_("V","L",&ne,&Q[0][0],&ne,ev,work,&nw,iw,&ni,&info);
    assert(!info);
    double weight[E],sum=0.;
    for(int i=0;i<E;i++){weight[i]=exp((ev[0]-ev[i])/temp);sum+=weight[i];}
    double beta=ev[0]-temp*log(sum);
    for(int f=0;f<NT;f++)for(int i=0;i<3;i++)v[offV+21*f+6+i]-=.5*beta;
    double exact,val=evaluate(b,v,gv,faces,nf,pairs,np,mu0,&exact);
    memcpy(g,gv,offV*8);
    double alpha=0.;
    for(int f=0;f<NT;f++)for(int i=0;i<3;i++)alpha-=.5*gv[offV+21*f+6+i];
    int rank=0;
    double KP[E][N]{},U[N][N]{},P[E][E]{};
    for(int k=0;k<E&&weight[k]>1.e-18;k++){
        rank++;
        double w=weight[k]*alpha/sum;double R[N]{};
        for(int i=0;i<E;i++){
            double t=Q[k][i];
            for(int j=0;j<N;j++)R[j]+=K0[i][j]*t;
        }
        for(int i=0;i<E;i++){
            double t=Q[k][i]*w;
            for(int j=0;j<N;j++)KP[i][j]+=4*t*R[j];
            for(int j=0;j<E;j++)P[i][j]+=t*Q[k][j];
        }
        for(int i=0;i<N;i++)for(int j=0;j<N;j++)U[i][j]+=2*w*R[i]*R[j];
    }
    trace[0]=exact;trace[1]=rank;trace[2]=beta;
    for(int f=0;f<NT;f++){
        auto nodes=b.f[f],slots=b.e[f];
        auto u=gv+offV+21*f;
        auto B=H33::sym(u+6),T=H33::read(u+12);
        auto Z=H33::sym(u)+2.*(h[f]*B*h[f].T());
        H33 V0;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)V0[i][j]=U[nodes[i]][nodes[j]];
        auto R=.5*(T*h[f].T());
        auto Lp=2.*((Z+R+R.T()+Wi[f]*V0*Wi[f])*L0[f]);
        auto hp=W[f]*(T+4.*(h[f]*B));
        memcpy(g+offV+9*f,&Lp,9*8);
        for(int j=0;j<6;j++)g[offV+378+6*f+j]=u[6+j]+(j<3?1.:2.)*P[slots[aa[j]]][slots[bb[j]]];
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)g[offV+630+9*f+3*i+j]=hp[i][j]+KP[slots[j]][nodes[i]];
    }
    return val;
}
struct Price3 {
    double l[3],g[3][3],m[3],W[3][3],B[3][3];
};
struct Gridnum { double t,x,c,p,b,q,z; };
inline double proxy(const Gridnum& a,const Gridnum& b,const Gridnum& c,double h,double ang,double l){
    double t=(1+a.t-b.t-c.t)/h;
    return a.c+(a.q+a.z/(1+10*abs(t)))*t+a.p*(b.t+c.t)+a.b*h+l*ang;
}
inline double angular(int i,const Price3 &p,double q,const Gridnum& a,const Gridnum& b,const Gridnum& c) {
    return q-(p.m[i]+p.g[i][0]*a.x+p.g[i][1]*b.x+p.g[i][2]*c.x);
}
inline double quadratic(const double (&M)[3][3],double x,double y,double z) {
    return x*(M[0][0]*x+2*M[0][1]*y+2*M[0][2]*z)+y*(M[1][1]*y+2*M[1][2]*z)+z*z*M[2][2];
}
inline double eval3(const Price3& p,const Gridnum& a,const Gridnum& b,const Gridnum& c){
    double h=sqrt(1-a.t*a.t-b.t*b.t-c.t*c.t+2*a.t*b.t*c.t);
    double u=atan2(h,a.t-b.t*c.t);
    double v=atan2(h,b.t-a.t*c.t);
    double w=atan2(h,c.t-a.t*b.t);
    return proxy(a,b,c,h,u,p.l[0])+proxy(b,c,a,h,v,p.l[1])+proxy(c,a,b,h,w,p.l[2])
      -.5*quadratic(p.B,a.x,b.x,c.x)
      -quadratic(p.W,angular(0,p,u,a,b,c),angular(1,p,v,a,b,c),angular(2,p,w,a,b,c));
}
extern "C" void grid3(const Price3* p,const Gridnum* T,int n,double* out){
 for(int i=0;i<NT;i++){
    auto a=T+i*3*n,b=a+n,c=b+n;
    for(int j=0;j<n;j++)for(int k=0;k<n;k++){
       #pragma omp simd
       for(int l=0;l<n;l++)out[l]=eval3(p[i],a[j],b[k],c[l]);
       out+=n;
    }
 }
}
