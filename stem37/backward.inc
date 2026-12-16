    double ga[NT][3],mean[N]{};
    fill(g+offC,g+offC+E,0.);
    for(int f=0;f<NT;f++){
       auto u=v+offV+28*f,r=gv+offV+28*f;
       auto a=r+21, y=r+24, z=o0[f], p=d0[f];
       for(int i=0;i<3;i++){
          double Gd=0,Gr=0;
          for(int k=0;k<3;k++){
             Gd+=BB[f][i][k]*(a[k]-p[k]*r[27])-2*u[12+3*k+i]*(y[k]-z[k]*r[27]);
             Gr+=2*W[f][i][k]*(y[k]-z[k]*r[27])-2*u[12+3*i+k]*(a[k]-p[k]*r[27]);
             r[12+3*i+k]-=2*(y[i]*p[k]+z[i]*(a[k]-p[k]*r[27]));
          }
          g[offC+b.e[f][i]]+=Gd;
          ga[f][i]=Gr;mean[b.f[f][i]]+=Gr;
       }
       for(int q0=0;q0<6;q0++){
          int i=aa[q0],k=bb[q0];double multi=(q0<3?1.:2.);
          r[q0]+=multi*(y[i]*z[k]+z[i]*y[k]-z[i]*z[k]*r[27]);
          r[6+q0]+=.5*multi*(a[i]*p[k]+p[i]*a[k]-p[i]*p[k]*r[27]);
       }
    }
    for(int i=0;i<N;i++)mean[i]/=degree[i];
    for(int f=0;f<NT;f++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)
       g[offC+b.e[f][j]]+=da[f][i][j]*(ga[f][i]-mean[b.f[f][i]])-jac[9*f+3*i+j]*ga[f][i];
