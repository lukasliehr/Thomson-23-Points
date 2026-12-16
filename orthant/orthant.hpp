#pragma once
#include <array>
#include "box.hpp"
struct CovData{
    int32_t center[63],form[42][21],shift[42][3][6],weight[42][6],nonnegative[7875];
};
struct CovLocal{
    B m[3],base[3],g[3][3],Bf[3][3],W[3][3];
    void charge(B *x,B *t,const array<double,3>& r,B di0,B di,B& cost,B *der)const{
        B dx[3],u[3],a[3],y[3],dv[3][3];
        for(int i=0;i<3;i++){dx[i]=x[i]-m[i];u[i]=t[i]-m[i];}
        for(int i=0;i<3;i++){
            int j=(i+1)%3,k=(i+2)%3;
            y[i]=pi*.5-atanB((x[i]-x[j]*x[k])*di0)-base[i];
            dv[i][i]=-di;
            dv[i][j]=di*(t[k]-t[i]*t[j])/(1-sq(t[j]));
            dv[i][k]=di*(t[j]-t[i]*t[k])/(1-sq(t[k]));
            double d=0;
            for(int q=0;q<3;q++){
               y[i]=y[i]-g[i][q]*dx[q];
               dv[i][q]=dv[i][q]-g[i][q];
               d=up(d+up(mag(dv[i][q])*r[q]));
               cost=cost-.5*Bf[i][q]*dx[i]*dx[q];
               der[i]=der[i]-Bf[i][q]*u[q];
            }
            a[i]=y[i]+B(-d,d);
        }
        for(int i=0;i<3;i++){
            B z=0;
            for(int j=0;j<3;j++){
                z=z-2*W[i][j]*a[j];
                cost=cost-W[i][j]*y[i]*y[j];
            }
            for(int q=0;q<3;q++)der[q]=der[q]+z*dv[i][q];
        }
    }
};
struct Orthant {
    B m[3],base[3],g[3][6],Bf[6][6],W[3][3];
    void restrict_to(int signs,CovLocal& t) const {
        for(int i=0;i<3;i++){
            int u=(signs>>i)&1,a=i+3*u;
            t.m[i]=m[i]; t.base[i]=base[i];
            for(int j=0;j<3;j++){
                int v=(signs>>j)&1,b=j+3*v;
                t.W[i][j]=W[i][j];
                t.g[i][j]=v?-g[i][b]:g[i][b];
                t.Bf[i][j]=u!=v?-Bf[a][b]:Bf[a][b];
            }
        }
    }
};
static_assert(sizeof(CovData)==(63+42*45+7875)*4);
struct Covariance {
    Orthant f[42];
    static constexpr int N=126+126-23;
    // A real preconditioner may be chosen by any method. Positive definiteness
    // of P^T Q P, verified by interval strict diagonal dominance, suffices.
    bool positive(B Q[N][N]){
        double L[N][N]{}, P[N][N]{};
        B A[N][N];
        for(int i=0;i<N;i++)for(int j=0;j<=i;j++){
            double x=.5*(Q[i][j].a+Q[i][j].b);
            for(int k=0;k<j;k++)x-=L[i][k]*L[j][k];
            if(i==j){if(!(x>0))return false;L[i][j]=sqrt(x);}
            else L[i][j]=x/L[j][j];
        }
        for(int j=0;j<N;j++)for(int i=j;i>=0;i--){
            double x=i==j?1.:0;
            for(int k=i+1;k<=j;k++)x-=L[k][i]*P[k][j];
            P[i][j]=x/L[i][i];
            if(!isfinite(P[i][j]))return false;
        }
        for(int i=0;i<N;i++)for(int j=0;j<N;j++){
            B v=0;
            for(int k=0;k<=j;k++)v=v+Q[i][k]*P[k][j];
            A[i][j]=v;
        }
        for(int i=0;i<N;i++){
            double d=0,z=0;
            for(int j=0;j<N;j++){
               B v=0;
               for(int k=0;k<=i;k++)v=v+P[k][i]*A[k][j];
               if(!finite(v))return false;
               if(i==j)d=v.a;else z=up(z+mag(v));
            }
            if(!(d>z))return false;
        }
        return true;
    }
    template<class Graph>
    bool setup(const Graph &graph,const CovData &d){
        B Q[N][N],beta[23];
        int vertex[42][3],cnt[23]{};
        int angle[23][9],u[23]{};
        for(int i=0;i<23;i++)beta[i]=-2*pi;
        int n=0,p=126;
        for(int i=0;i<23;i++)for(int j=0;j<__builtin_popcount(graph.adj[i])-1;j++)angle[i][j]=p++;
        assert(p==N);
        for(int i=0;i<23;i++)for(int j=i+1;j<23;j++)if(graph.adj[i]>>j&1)
        for(int k=j+1;k<23;k++)if((graph.adj[i]&graph.adj[j])>>k&1){
            assert(n<42);
            auto &o=f[n];int v[3]={i,j,k},e[3];
            for(int q=0;q<3;q++){
                int a=v[(q+1)%3],b=v[(q+2)%3];
                e[q]=graph.ids[a][b];assert(0<=e[q]&&e[q]<63);
                vertex[n][q]=v[q];cnt[v[q]]++;
                o.m[q]=ldexp(double(d.center[e[q]]),-20);
                assert(.3<o.m[q].a&&o.m[q].a<.82);
            }
            B *m=o.m,D2=1-sq(m[0])-sq(m[1])-sq(m[2])+2*m[0]*m[1]*m[2];
            if(D2.a<=0)return false;
            B di=inv(root(D2));
            int id[3][16],h[3]{};
            B val[3][16];
            for(int q=0;q<3;q++){
                int a=(q+1)%3,b=(q+2)%3,r=v[q];
                o.base[q]=pi*.5-atanB((m[q]-m[a]*m[b])*di);
                beta[r]=beta[r]+o.base[q];
                o.g[q][q]=-di;
                o.g[q][a]=di*(m[b]-m[q]*m[a])/(1-sq(m[a]));
                o.g[q][b]=di*(m[a]-m[q]*m[b])/(1-sq(m[b]));
                for(int l=0;l<6;l++){
                    if (l<3) o.g[q][l+3]=-o.g[q][l];
                    o.g[q][l]=o.g[q][l]+ldexp(double(d.shift[n][q][l]),-26);
                    id[q][h[q]]=e[l%3]+(l/3)*63;val[q][h[q]++]=-o.g[q][l];
                }
                int t=__builtin_popcount(graph.adj[r])-1;
                if(u[r]<t){
                    id[q][h[q]]=angle[r][u[r]];val[q][h[q]++]=1;
                }else {
                    assert(u[r]==t);
                    for(int l=0;l<t;l++){id[q][h[q]]=angle[r][l];val[q][h[q]++]=-1;}
                }
                u[r]++;
            }
            // W uses the ordering of the original 3 by 3 correction.
            const int a[6]={0,1,2,0,1,0},b[6]={0,1,2,1,2,2};
            for(int q=0;q<6;q++){
                o.W[a[q]][b[q]]=o.W[b[q]][a[q]]=ldexp(double(d.weight[n][q]),-28);
            }
            // B is stored by its diagonal, followed by its strict upper triangle.
            int slot=0;
            auto add=[&](int a,int b){
                B z=ldexp(double(d.form[n][slot++]),-28);
                o.Bf[a][b]=o.Bf[b][a]=z;
                int x=e[a%3]+63*(a/3), y=e[b%3]+63*(b/3);
                Q[x][y]=Q[x][y]+z;
                if(x!=y)Q[y][x]=Q[y][x]+z;
            };
            for(int q=0;q<6;q++)add(q,q);
            for(int q=0;q<6;q++)for(int l=q+1;l<6;l++)add(q,l);
            assert(slot==21);
            for(int j1=0;j1<3;j1++)for(int j2=0;j2<3;j2++)
            for(int a1=0;a1<h[j1];a1++)for(int a2=0;a2<h[j2];a2++){
                int x=id[j1][a1],y=id[j2][a2];
                Q[x][y]=Q[x][y]+2*o.W[j1][j2]*val[j1][a1]*val[j2][a2];
            }
            n++;
        }
        assert(n==42);
        for(int i=0;i<23;i++)assert(cnt[i]==__builtin_popcount(graph.adj[i]));
        for(int a=0;a<42;a++)for(int q=0;q<3;q++){
            int i=vertex[a][q];
            f[a].base[q]=f[a].base[q]-beta[i]/cnt[i];
        }
        // Both components of every split edge are nonnegative.
        int pos=0;
        for(int i=0;i<126;i++)for(int j=i+1;j<126;j++) {
            int32_t z=d.nonnegative[pos++];
            if(z<0)return false;
            Q[i][j]=Q[i][j]-ldexp(double(z),-28);
            Q[j][i]=Q[j][i]-ldexp(double(z),-28);
        }
        assert(pos==7875);
        return positive(Q);
    }
};
