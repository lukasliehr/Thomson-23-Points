static void residual(const CovLocal& f,V *x,V *t,const Z* r,V di0,V di,V& cost,V* der) {
    V dx[3],u[3],a[3],y[3],dv[3][3];
    for(int i=0;i<3;i++){dx[i]=x[i]-V(f.m[i]);u[i]=t[i]-V(f.m[i]);}
    for(int i=0;i<3;i++){
        int j=(i+1)%3,k=(i+2)%3;
        y[i]=V(pi*.5)-at8((x[i]-x[j]*x[k])*di0)-V(f.base[i]);
        dv[i][i]=-di;
        dv[i][j]=di*(t[k]-t[i]*t[j])/(1-squared(t[j]));
        dv[i][k]=di*(t[j]-t[i]*t[k])/(1-squared(t[k]));
        Z d=Eight::z(0);
        for(int q=0;q<3;q++){
           y[i]=y[i]-V(f.g[i][q])*dx[q];
           dv[i][q]=dv[i][q]-V(f.g[i][q]);
           d=upadd(d,upmul(dv[i][q].mag(),r[q]));
           cost=cost-.5*V(f.Bf[i][q])*dx[i]*dx[q];
           der[i]=der[i]-V(f.Bf[i][q])*u[q];
        }
        a[i]=y[i]+V(-d,d);
    }
    for(int i=0;i<3;i++){
        V qz=0.;
        for(int j=0;j<3;j++){
            qz=qz-2*V(f.W[i][j])*a[j];
            cost=cost-V(f.W[i][j])*y[i]*y[j];
        }
        for(int q=0;q<3;q++)der[q]=der[q]+qz*dv[i][q];
    }
}
