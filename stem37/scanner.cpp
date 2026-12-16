/* Numerical proposal only. No interval decisions. */
#include <cmath>
#include <cstddef>
using namespace std;
struct Cell {
 double g[3][3],B[3][3],W[3][3],offset[3],mu[3],lam[3];
};
inline double sq(double x){return x*x;}
inline double cost(const double M[3][3],double x,double y,double z){
 return M[0][0]*x*x+M[1][1]*y*y+M[2][2]*z*z+2.*(M[0][1]*x*y+M[0][2]*x*z+M[1][2]*y*z);
}
extern "C" void scan(int n,int mask, const Cell*__restrict cases, const double*__restrict terms,double*__restrict out){
 for(int f=0;f<42;f++) {
   auto& F=cases[f];
   auto A=terms+18*f*n;
   auto B=A+6*n;
   auto C=B+6*n;
   for(int i=0;i<n;++i){
    double x=A[i],vx=x-F.mu[0];
    for(int j=0;j<n;++j){
      double y=B[j],vy=y-F.mu[1];
      auto p=out+((f*n+i)*n+j)*n;
      double c0=A[i+n]+B[j+n]+y*A[i+4*n]+x*B[j+4*n];
      double dx=x+1.-y,dy=2.-dx;
      double z0=F.offset[0]+F.g[0][0]*vx+F.g[0][1]*vy;
      double z1=F.offset[1]+F.g[1][0]*vx+F.g[1][1]*vy;
      double z2=F.offset[2]+F.g[2][0]*vx+F.g[2][1]*vy;
      #pragma omp simd
      for(int k=0;k<n;++k) {
        double z=C[k],vz=z-F.mu[2];
        double d2=1.-x*x-y*y-z*z+2.*x*y*z;
        double d=sqrt(d2),di=1./d;
        double a=atan2(d,x-y*z),b=atan2(d,y-x*z),c=atan2(d,z-x*y);
        double r0=a-z0-F.g[0][2]*vz,r1=b-z1-F.g[1][2]*vz,r2=c-z2-F.g[2][2]*vz;
        double jx=(dx-z)*di,jy=(dy-z)*di,jz=(1.+z-x-y)*di;
        double v=c0+C[k+n]+z*(A[i+4*n]+B[j+4*n])+(x+y)*C[k+4*n]+d*(A[i+5*n]+B[j+5*n]+C[k+5*n])+
            F.lam[0]*a+F.lam[1]*b+F.lam[2]*c+
            jx*(A[i+2*n]+A[i+3*n]/(1.+10.*abs(jx)))+
            jy*(B[j+2*n]+B[j+3*n]/(1.+10.*abs(jy)))+
            jz*(C[k+2*n]+C[k+3*n]/(1.+10.*abs(jz)))-
            .5*cost(F.B,vx,vy,vz)-cost(F.W,r0,r1,r2);
        p[k]=(mask&&.3439*d2<1.3122*(1.-x)*(1.-y)*(1.-z)-1.e-13)?1.e6:v;
      }
    }
   }
 }
}
