#pragma once
#include "predict.h"
// Numerical proposal refinement only. Every positive decision is independently checked in screen.h.
using v16=__m512;
inline v16 vec(float a){return _mm512_set1_ps(a);}
inline float dot(const Factors& A,const Factors& B){
  v16 p=vec(0),q=vec(0);
  for(int l=0;l<K;l++)for(int k=0;k<24;k++){
   p+=_mm512_load_ps(A.x[l][k])*_mm512_load_ps(B.x[l][k]);
   q+=_mm512_load_ps(A.x[l][k]+16)*_mm512_load_ps(B.x[l][k]+16);
  }
  return _mm512_reduce_add_ps(p+q);
}
inline void axpy(Factors& F,const Factors& G,float w){
 for(int l=0;l<K;l++)for(int k=0;k<24;k++)for(int i=0;i<32;i++)F.x[l][k][i]+=w*G.x[l][k][i];
}
inline void scale(Factors& F,float w){
 for(int l=0;l<K;l++)for(int k=0;k<24;k++)for(float& v:F.x[l][k])v*=w;
}
inline void diff(Factors& F,const Factors& A,const Factors& B){
 for(int l=0;l<K;l++)for(int k=0;k<24;k++)for(int i=0;i<32;i++)F.x[l][k][i]=A.x[l][k][i]-B.x[l][k][i];
}
inline void gemm(const float A[24][32],const float B[24][32],float C[24][32]){
 for(int i=0;i<24;i++){
   v16 a=vec(0),b=vec(0);
   for(int k=0;k<24;k++){v16 t=vec(A[i][k]);a+=t*_mm512_load_ps(B[k]);b+=t*_mm512_load_ps(B[k]+16);}
   _mm512_store_ps(C[i],a);_mm512_store_ps(C[i]+16,b);
 }
}
constexpr int MAXG=96;
struct Points{
 float t[MAXG][7];
 void make(int slot,int n,int name=0,float c0=.338f,float c1=.515f,float c2=.53f){
   const double a[]={11732305040.,-68050475672.,-22808683318.,-13242048798.,-3778974158.,-924865392.,-858694740.};
   const double o[]={12719414246.,-60549037362.,-20884724992.,-10116157364.,-3677367387.,3311795835.,-3474262792.};
   for(int k=0;k<n;k++){
     double lo=slot==5?.3122:slot>=6?-1:(2*slot*.3122*.3122/(1.+(slot-1)*.808)-1);
     double hi=slot==0?c0:slot==1?c1:slot==5?.808:slot>=6?.517:c2;
     bool edge=slot==5;
     int j=k,m=n;
     if(slot==7){
       if(k<n*2/3)m=n*2/3;
       else{j=k-n*2/3;m=n-n*2/3;lo=.68;hi=.808;edge=true;}
     }
     double x=lo+(hi-lo)*j/(m-1);
     double z=(x-.56)/.26;
     double value=-1/sqrt(2-2*x);
     if(edge){
        double r=1,s=z;
        for(int l=0;l<=6;l++){value-=(name==0?a[l]:.9*o[l])*r/1e12;double w=2*z*s-r;r=s;s=w;}
     }
     t[k][0]=float(value);
     double y=1,v=x;
     for(int l=1;l<=6;l++){t[k][l]=float(2*v);double w=((2*l+1)*x*v-l*y)/(l+1);y=v;v=w;}
   }
 }
};
struct alignas(64) Grid{
 Points p[8];int n;
 void build(int bins,int name=0,float c0=.338f,float c1=.515f,float c2=.53f){
    n=bins;assert(n<=MAXG&&n>=12);
    for(int i=0;i<=7;i++)p[i].make(i,bins,name,c0,c1,c2);
 }
};
struct Groups{
 struct Id{int i,j;};
 Id cells[8][256];int num[8]{};
 void set(const Graph& G){
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
    int t=G.slot[i][j];cells[t][num[t]++]={i,j};
  }
  for(int i=0;i<8;i++)for(int j=num[i];j%16;j++)cells[i][j]={N,N};
 }
};
struct Relax{
 Groups groups;
 const Grid* grid;
 const Graph& graph;
 const Table& table;
 Packed packed;
 float mu=0,threshold=0,best=5.f;
 int calls=0,proved=0;
 Wide floor=0;
 float prec[K]={.047f,.057f,.08f,.106f,.18f,.31f};
 Relax(const Graph&g,const Table&t):graph(g),table(t){groups.set(g);}
 void convert(Factors& x, bool reverse){
   for(int l=0;l<K;l++){
    float s=reverse?1/prec[l]:prec[l];
    for(float&v:x.x[l][0])v*=s;
   }
 }
 double evaluate(const Factors&x, Factors&grad){
   ++calls;
   Factors F=x;convert(F,false);
   Factors Z,D;
   double val=203.930190663;
   for(int l=0;l<K;l++){
    alignas(64) float A[24][32]{};
    for(int i=0;i<24;i++)for(int j=0;j<N;j++)A[j][i]=F.x[l][i][j];
    gemm(A,F.x[l],Z.x[l]);
    for(int i=0;i<N;i++){val+=Z.x[l][i][i];D.x[l][i][i]=2;}
   }
   double bound=val;
   int n=grid->n;
   for(int s=0;s<8;s++){
    int count=groups.num[s];const auto* T=grid->p[s].t;
    for(int base=0;base<count;base+=16){
      alignas(64) float co[K][16];
      const auto* ids=groups.cells[s]+base;
      for(int l=0;l<K;l++)for(int j=0;j<16;j++)co[l][j]=Z.x[l][ids[j].i][ids[j].j];
      v16 r[K],Y[MAXG],best0=vec(-1e10f);
      for(int l=0;l<K;l++)r[l]=_mm512_load_ps(co[l]);
      for(int j=0;j<n;j++){
         auto a=vec(T[j][0]);
         for(int l=0;l<K;l++)a+=r[l]*vec(T[j][1+l]);
         Y[j]=a;best0=_mm512_max_ps(best0,a);
      }
      __mmask16 mask=(1<<min(16,count-base))-1;
      double vmax=_mm512_mask_reduce_add_ps(mask,best0);bound+=vmax;
      v16 shift=best0-vec(mu);
      for(int it=0;it<5;it++){
        v16 sum=vec(-mu),ct=vec(0);
        for(int j=0;j<n;j++){
          v16 v=Y[j]-shift;
          sum+=_mm512_max_ps(v,vec(0));
          ct=_mm512_mask_add_ps(ct,_mm512_cmp_ps_mask(v,vec(0),_CMP_GT_OQ),ct,vec(1));
        }
        shift+=sum/_mm512_max_ps(ct,vec(1));
      }
      v16 sum=vec(0),move=vec(0),H[K];
      for(int l=0;l<K;l++)H[l]=vec(0);
      for(int j=0;j<n;j++){
        v16 u=_mm512_max_ps(Y[j]-shift,vec(0));
        if(!_mm512_cmp_ps_mask(u,vec(0),_CMP_GT_OQ))continue;
        sum+=u;move+=u*u;
        for(int l=0;l<K;l++)H[l]+=u*vec(T[j][l+1]);
      }
      v16 inv=vec(1)/_mm512_max_ps(sum,vec(1e-10f));
      val+=_mm512_mask_reduce_add_ps(mask,shift+vec(.5f)*move*inv);
      for(int l=0;l<K;l++){
        _mm512_store_ps(co[l],H[l]*inv);
        for(int j=0;j<min(16,count-base);j++){
           auto [a,b]=ids[j];D.x[l][a][b]=D.x[l][b][a]=co[l][j];
        }
      }
    }
   }
   if(bound<best){
      best=bound;
      if(best<threshold&&pack(F,packed)){
          floor=prove(packed,graph,table,4);
          if(floor<=cut&&floor>cut-DEN/100)floor=prove(packed,graph,table,5);
          if(floor>cut){proved=calls;return val;}
          threshold=best-float(max(.0002,.7*double(cut-floor)/double(DEN)));
      }
   }
   for(int l=0;l<K;l++)gemm(F.x[l],D.x[l],grad.x[l]);
   convert(grad,false);
   return val;
 }
 struct Hist {Factors s,y;float a=0,rho=0;};
 int solve(Factors& x,int iters,float smoothing,float stop){
    constexpr int M=5;
    Hist h[M];int end=0;
    mu=smoothing;
    threshold=stop;best=5;
    Factors g,u,w,y;
    double v=evaluate(x,g);
    float rate=.003f;
    if(proved)return proved;
    for(int it=0;it<iters;it++){
      u=g;int n0=max(end-M,0);
      for(int i=end;i>n0;i--){
          Hist& p=h[(i-1)%M];p.a=p.rho*dot(p.s,u);axpy(u,p.y,-p.a);
      }
      scale(u,rate);
      for(int i=n0;i<end;i++){
          Hist& p=h[i%M];axpy(u,p.s,p.a-p.rho*dot(p.y,u));
      }
      float dn=dot(u,g),step=1;
      double z;
      for(int k=0;k<9;k++){
         y=x;axpy(y,u,-step);
         z=evaluate(y,w);
         if(proved)return proved;
         if(z<=v-.0001*step*dn+3e-6)break;
         step*=max(.10,std::min(.45,.5*step*dn/(z-v+step*dn)));
      }
      auto& p=h[end%M];
      diff(p.s,y,x);diff(p.y,w,g);
      float sy=dot(p.s,p.y);
      if(sy>1e-15){
          p.rho=1/sy;end++;rate=sy/dot(p.y,p.y);
      }else end=0;
      v=z;x=y;g=w;
    }
    return 0;
 }
};
