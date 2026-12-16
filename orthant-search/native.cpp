// Proposal accelerator. Accepted rows are always verified by the published verifier.
#include "lift.cpp"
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
struct H36 {
    double z[3][6];
    double* operator[](int i){return z[i];}
    const double* operator[](int i)const{return z[i];}
};
inline H36 operator*(const H33& x,const H36& y) {
   H36 z;
   for(int i=0;i<3;i++)for(int j=0;j<6;j++)
     z[i][j]=x[i][0]*y[0][j]+x[i][1]*y[1][j]+x[i][2]*y[2][j];
   return z;
}
inline H33 prodT(const H36& x,const H36& y){
    H33 z;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)
        for(int k=0;k<6;k++)z[i][j]+=x[i][k]*y[j][k];
    return z;
}
constexpr int U=2*E,ns=2016;
constexpr int ai[21]={0,1,2,3,4,5,0,0,0,0,0,1,1,1,1,2,2,2,3,3,4};
constexpr int bi[21]={0,1,2,3,4,5,1,2,3,4,5,2,3,4,5,3,4,5,4,5,5};
extern "C" double opt_eval(const Base& b,const double* x,double* g,const double* faces,int nf,
        const double* pairs,int np,double mu0,double temp,const double* jac,double* trace,
        const int* ij,int nZ){
    double v[sz],gv[sz];memcpy(v,x,offV*8);
    H33 W[NT],Wi[NT],L0[NT];
    H36 h[NT];
    double A[U][N]{},K0[U][N]{},S0[N][N]{},Q[U][U]{};
    int pos[NT][6];
    for(int f=0;f<NT;f++){
        auto nodes=b.f[f];auto s=pos[f];
        for(int k=0;k<3;k++){s[k]=b.e[f][k];s[k+3]=s[k]+E;}
        L0[f]=H33::read(x+offV+9*f);
        memcpy(&h[f],x+offV+1260+18*f,18*8);
        W[f]=L0[f]*L0[f].T();
        for(int i=0;i<3;i++)W[f][i][i]+=.0001;
        Wi[f]=W[f].inv();
        auto WH=W[f]*h[f];
        auto u=v+offV+45*f;
        for(int j=0;j<6;j++)u[j]=W[f][aa[j]][bb[j]];
        for(int j=0;j<21;j++){
            int i=ai[j],k=bi[j];double z=x[offV+378+21*f+j];
            Q[s[i]][s[k]]+=z;
            if(i!=k)Q[s[k]][s[i]]+=z;
            double y=0.;for(int l=0;l<3;l++)y+=h[f][l][i]*WH[l][k];
            u[6+j]=2.*y+z;
        }
        memcpy(u+27,&WH,18*8);
        for(int i=0;i<3;i++)for(int k=0;k<3;k++){
            S0[nodes[i]][nodes[k]]+=Wi[f][i][k];
            double d=jac[9*f+3*i+k];
            A[s[k]][nodes[i]]+=d+h[f][i][k];
            A[s[k+3]][nodes[i]]+=-d+h[f][i][k+3];
        }
    }
    for(int k=0;k<nZ;k++)Q[ij[2*k]][ij[2*k+1]]-=x[offV+ns+k];
    memcpy(K0,A,sizeof A);
    int nn=N,ne=U,info;
    dposv_("L",&nn,&ne,&S0[0][0],&nn,&K0[0][0],&nn,&info);
    assert(!info);
    for(int i=0;i<U;i++)for(int j=i;j<U;j++){
        double d=0.;for(int k=0;k<N;k++)d+=A[i][k]*K0[j][k];
        Q[i][j]+=2*d;Q[j][i]=Q[i][j];
    }
    double ev[U],work[42000];int iw[1100],nw=42000,ni=1100;
    dsyevd_("V","L",&ne,&Q[0][0],&ne,ev,work,&nw,iw,&ni,&info);
    assert(!info);
    double weight[U],sum=0.;
    for(int i=0;i<U;i++){weight[i]=exp((ev[0]-ev[i])/temp);sum+=weight[i];}
    double beta=ev[0]-temp*log(sum);
    for(int f=0;f<NT;f++)for(int i=0;i<6;i++)v[offV+45*f+6+i]-=.5*beta;
    double exact,val=evaluate(b,v,gv,faces,nf,pairs,np,mu0,&exact);
    memcpy(g,gv,offV*8);
    double alpha=0.;
    for(int f=0;f<NT;f++)for(int i=0;i<6;i++)alpha-=.5*gv[offV+45*f+6+i];
    int rank=0;
    double KP[U][N]{},U1[N][N]{},P[U][U]{};
    for(int k=0;k<U&&weight[k]>1.e-18;k++){
        rank++;
        double w=weight[k]*alpha/sum;double R[N]{};
        for(int i=0;i<U;i++){
            double t=Q[k][i];
            for(int j=0;j<N;j++)R[j]+=K0[i][j]*t;
        }
        for(int i=0;i<U;i++){
            double t=Q[k][i]*w;
            for(int j=0;j<N;j++)KP[i][j]+=4*t*R[j];
            for(int j=0;j<U;j++)P[i][j]+=t*Q[k][j];
        }
        for(int i=0;i<N;i++)for(int j=0;j<N;j++)U1[i][j]+=2*w*R[i]*R[j];
    }
    trace[0]=exact;trace[1]=rank;trace[2]=beta;
    for(int f=0;f<NT;f++){
        auto nodes=b.f[f];auto s=pos[f];
        auto u=gv+offV+45*f;
        double B[6][6];
        for(int j=0;j<21;j++){
            int i=ai[j],k=bi[j];
            B[i][k]=B[k][i]=u[6+j]*(i==k?1.:.5);
            g[offV+378+21*f+j]=u[6+j]+(i==k?1.:2.)*P[s[i]][s[k]];
        }
        H36 T,Y{},M0;
        memcpy(&T,u+27,18*8);
        for(int i=0;i<3;i++)for(int j=0;j<6;j++){
            for(int k=0;k<6;k++)Y[i][j]+=h[f][i][k]*B[k][j];
            M0[i][j]=T[i][j]+4.*Y[i][j];
        }
        auto Z=H33::sym(u)+2.*prodT(Y,h[f]);
        H33 V0;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)V0[i][j]=U1[nodes[i]][nodes[j]];
        auto R=.5*prodT(T,h[f]);
        auto Lp=2.*((Z+R+R.T()+Wi[f]*V0*Wi[f])*L0[f]);
        auto hp=W[f]*M0;
        memcpy(g+offV+9*f,&Lp,9*8);
        for(int i=0;i<3;i++)for(int j=0;j<6;j++)g[offV+1260+18*f+6*i+j]=hp[i][j]+KP[s[j]][nodes[i]];
    }
    for(int k=0;k<nZ;k++)g[offV+ns+k]=-2.*P[ij[2*k]][ij[2*k+1]];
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
    int m=0;while(m<n&&c[m].x<0.)m++;
    for(int j=0;j<n;j++)for(int k=0;k<n;k++){
       int z=8*i+(a[j].x<0.)+2*(b[k].x<0.);
       #pragma omp simd
       for(int l=0;l<m;l++)out[l]=eval3(p[z+4],a[j],b[k],c[l]);
       #pragma omp simd
       for(int l=m;l<n;l++)out[l]=eval3(p[z],a[j],b[k],c[l]);
       out+=n;
    }
 }
}
