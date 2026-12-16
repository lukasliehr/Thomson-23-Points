#include "predict.h"
extern "C" void start(const char*line,double*data){
 Model m[5][2]; ifstream f("weights.bin",ios::binary);assert(f.read((char*)m,sizeof m));
 Graph g;g.parse(line);Factors F;m[4][0].predict(g,F);
 for(int i=0;i<6;i++)for(int j=0;j<24;j++)for(int k=0;k<23;k++)*data++=F.x[i][j][k];
}
double smooth(int n,double*t,double mu,double* p,double &bound){
 double mx=*max_element(t,t+n);
 bound=mx; double x=mx-mu;
 for(int k=0;k<12;k++){
   double s=-mu;int m=0;
   for(int j=0;j<n;j++){m+=(t[j]>x);s+=max(0.,t[j]-x);}
   if(abs(s)<mu*1.e-9)break;x+=s/max(1,m);
 }
 double y=0;
 for(int j=0;j<n;j++){double q=max(0.,t[j]-x);p[j]=q/mu;y+=q*q;}
 return x+.5*y/mu;
}
extern "C" double eval(const double* xx,double *gg,const int*args,const double*spe,const double*ev,const double*M,double mu,double tau,int n,int m,int mode,const double*scale,double*vals){
 const int *tri=args,*ee=tri+126,*te=ee+63,*fs=te+126,*I=fs+126,*J=I+253,*deg=J+253;
 constexpr int NX=2039+6*24*23;
 double x[NX],g[NX]={};
 for(int i=0;i<NX;i++)x[i]=xx[i]*scale[i];
 double value=203.930190663;
 const double*F=x+2039;double *G=g+2039;
 for(int i=0;i<6*24*23;i++){value+=F[i]*F[i];G[i]=2*F[i];}
 int e=0;
 for(int p=0;p<253;p++){
    int i=I[p],j=J[p];
    double gram[6]={},cor[10]={};bool edge=e<63&&p==ee[e];
    for(int k=0;k<6;k++)for(int r=k*24;r<(k+1)*24;r++)gram[k]+=F[r*23+i]*F[r*23+j];
    if(edge)for(int h=0;h<10;h++)cor[h]=x[779+fs[2*e]*10+h]+x[779+fs[2*e+1]*10+h];
    double y[256],pr[256];auto pts=spe+p*n*7;
    for(int t=0;t<n;t++){
       double v=pts[t*7];for(int k=0;k<6;k++)v+=gram[k]*pts[t*7+1+k];
       if(edge)for(int k=0;k<10;k++)v-=cor[k]*ev[10*t+k];
       y[t]=v;
    }
    value+=smooth(n,y,mu,pr,vals[p]);double a[6]={},b[10]={};
    for(int t=0;t<n;t++)if(pr[t]>0){
       for(int k=0;k<6;k++)a[k]+=pr[t]*pts[7*t+1+k];
       if(edge)for(int k=0;k<10;k++)b[k]-=pr[t]*ev[10*t+k];
    }
    for(int k=0;k<6;k++)for(int r=k*24;r<(k+1)*24;r++){G[r*23+i]+=a[k]*F[r*23+j];G[r*23+j]+=a[k]*F[r*23+i];}
    if(edge){for(int k=0;k<10;k++)for(int r=0;r<2;r++)g[779+fs[2*e+r]*10+k]+=b[k];e++;}
 }
 for(int j=0;j<23;j++){double a=(2.-deg[j]*23./63)*M_PI;value+=x[j]*a;g[j]+=a;}
 for(int j=0;j<42;j++){
    int id[69];double a[69],b[69]={};
    for(int k=0;k<3;k++)id[k]=tri[j*3+k];
    for(int k=0;k<36;k++)id[3+k]=23+12*te[j*3+k/12]+k%12;
    for(int k=0;k<30;k++)id[39+k]=779+30*j+k;
    for(int k=0;k<69;k++)a[k]=-x[id[k]];
    double v[1024],w[1024];assert(m<=1024);
    for(int t=0;t<m;t++){
      double s=0;for(int k=0;k<69;k++)s+=a[k]*M[69*t+k];
      v[t]=s;
    }
    double unused;
    value+=smooth(m,v,tau,w,unused);
    for(int t=0;t<m;t++)if(w[t]>0)for(int k=0;k<69;k++)b[k]-=w[t]*M[69*t+k];
    for(int k=0;k<69;k++)g[id[k]]+=b[k];
    M+=69*m;
 }
 for(int i=0;i<NX;i++)gg[i]=g[i]*scale[i];
 return value;
}
