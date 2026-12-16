    constexpr int offC=offV+1008;
    double d0[NT][3],a0[NT][3],da[NT][3][3]{},sum0[N]{};int degree[N]{};
    for(int f=0;f<NT;f++){
      double m[3];
      for(int i=0;i<3;i++){int e=b.e[f][i];d0[f][i]=x[offC+e];m[i]=tau[e]+d0[f][i];}
      double h0=sqrt(1-m[0]*m[0]-m[1]*m[1]-m[2]*m[2]+2*m[0]*m[1]*m[2]);
      for(int i=0;i<3;i++){
          int j=(i+1)%3,k=(i+2)%3,r=b.f[f][i];
          a0[f][i]=atan2(h0,m[i]-m[j]*m[k])-alpha0[3*f+i];
          sum0[r]+=a0[f][i];degree[r]++;
          da[f][i][i]=-1./h0;
          da[f][i][j]=(m[k]-m[i]*m[j])/(h0*(1.-m[j]*m[j]));
          da[f][i][k]=(m[j]-m[i]*m[k])/(h0*(1.-m[k]*m[k]));
      }
    }
    for(int i=0;i<N;i++)sum0[i]/=degree[i];
    H33 BB[NT];double o0[NT][3];
    for(int f=0;f<NT;f++){
       auto u=v+offV+28*f;
       for(int i=0;i<6;i++)BB[f][aa[i]][bb[i]]=BB[f][bb[i]][aa[i]]=u[6+i];
       for(int i=0;i<3;i++){
           double a=a0[f][i]-sum0[b.f[f][i]];
           for(int j=0;j<3;j++)a-=jac[9*f+3*i+j]*d0[f][j];
           o0[f][i]=a;
       }
       u[27]=0;
       for(int i=0;i<3;i++){
           double a=0,b0=0;
           for(int j=0;j<3;j++){
               a+=BB[f][i][j]*d0[f][j]-2*u[12+3*j+i]*o0[f][j];
               b0+=W[f][i][j]*o0[f][j]-u[12+3*i+j]*d0[f][j];
           }
           u[21+i]=a;u[24+i]=2*b0;u[27]-=.5*a*d0[f][i]+b0*o0[f][i];
       }
    }
