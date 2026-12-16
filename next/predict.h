#pragma once
#include "screen.h"
// All numerical functions are untrusted proposal code only.
struct alignas(64) Mat{float a[24][32]{};
 float* operator[](int i){return a[i];}
};
inline void mul(Mat& C,Mat& A,Mat& B){
 for(int i=0;i<N;i++){
    auto x=_mm512_setzero_ps(),y=x;
    for(int k=0;k<N;k++){
       auto t=_mm512_set1_ps(A[i][k]);
       x=_mm512_fmadd_ps(t,_mm512_load_ps(B[k]),x);
       y=_mm512_fmadd_ps(t,_mm512_load_ps(B[k]+16),y);
    }
    _mm512_store_ps(C[i],x);_mm512_store_ps(C[i]+16,y);
 }
}
struct Model {
 float w[K][41];
 void predict(const Graph& G,Factors& F)const {
   Mat A,P,B,H,L,M,T,C,X,Y,J;
   alignas(64) float u[32]{},b[32]{},o[32]{},q[32]{},y[32]{},u2[32]{},u3[32]{};
   for(int i=0;i<G.n;i++){
       int d=pop(G.adj[i]);b[i]=1/sqrtf(d);
       u[i]=(d-5.5f)*.5f;u2[i]=u[i]*u[i];u3[i]=.65f*u[i]*u2[i];
   }
   for(int i=0;i<N;i++)for(int j=0;j<N;j++) {
      auto a=A[i][j]=(G.adj[i]>>j)&1;
      B[i][j]=a*b[i]*b[j];
      float p=P[i][j]=pop(G.adj[i]&G.adj[j]);
      if(p>2&&i!=j)y[i]+=p*.05f;
      o[i]+=a*u[j]/3;q[i]+=a*u2[j]/3;
      L[i][j]=B[i][j]*u[j];
   }
   mul(C,P,A);mul(H,B,B);mul(M,L,B);mul(T,B,H);
   for(int i=0;i<N;i++)for(int j=0;j<N;j++){
       X[i][j]=(C[i][j]-12*A[i][j])*A[i][j];
   }
   mul(Y,X,B);mul(J,M,B);
   for(int k=0;k<K;k++){
     const float* t=w[k]; const float *a=t+9;
     float* g=F.x[k][0];
     for(int i=0;i<N;i++)g[i]=t[0]+u[i]*t[1]+u2[i]*t[2]+o[i]*t[3]+(i>=G.n)*t[4]+o[i]*u[i]*t[5]+q[i]*t[6]+y[i]*t[7]+u3[i]*t[8];
     for(int i=0;i<N;i++){
        float* v=F.x[k][i+1];
        float f0=a[0]-a[2]+a[4]*u[i]+a[9]*o[i]+a[10]*u2[i]+a[17]*q[i]+a[18]*u[i]*o[i]+a[19]*y[i]+a[21]*u3[i];
        float f1=2*a[1]-5*a[3]+a[5]*u[i]+a[16]*o[i]+a[28]*u2[i];
        float f2=a[6]+a[20]*u[i], f3=6*a[2]+a[23]*u[i],f4=a[7]+a[22];
        for(int j=0;j<32;j++){
           float p=P[i][j],g0=A[i][j],r=C[i][j],z=X[i][j];
           v[j]=B[i][j]*(f1+u[j]*f2+o[j]*a[15]+u2[j]*a[29])
            +H[i][j]*(f3+f4*u[j])+18*a[3]*T[i][j]+M[i][j]*a[8]+(a[30]+a[31])*J[i][j]
            +a[11]*.1f*u[i]*u[j]
            +(1-g0)*p*(a[12]*.07f*(p-1)+a[14]*.01f*r)
            +a[13]*.03f*r*g0 + (i!=j)*(1-g0)*p*max(p-2,0.f)*.05f*a[24]
            +.15f*(a[25]*z+a[26]*Y[i][j])+.10f*a[27]*z*u[j];
        }
        v[i]+=f0;
     }
     alignas(64) float s[32]{};
     for(int i=1;i<=N;i++)for(int j=0;j<32;j++)s[j]+=F.x[k][i][j];
     for(int i=1;i<=N;i++)for(int j=0;j<32;j++)F.x[k][i][j]-=s[j]/N;
   }
 }
};
