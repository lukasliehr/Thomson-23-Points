// Scalar cross-check of the packed bounds, independent of the vectorized multiply and reduce.
#include "bonus.h"
#include <iostream>
using namespace std;
struct Scalar {
 const Packed &p;
 L coeff(int d,int i,int j)const{
   L q=0;for(auto&r:p.v[d])q+=L(r[i])*r[j];
   return q;
 }
 Wide constant()const{
   Wide s=0; for(auto&layer:p.v)for(auto&r:layer)for(int x:r)s-=Wide(x)*x*(1<<26);
   return s;
 }
 template<int B> Wide cost(int i,int j,const Wire(&tab)[B])const{
    Wide ans=Wide(1)<<106;
    L h[K];for(int l=0;l<K;l++)h[l]=coeff(l,i,j);
    for(auto&w:tab)for(int i0=0;i0<8;i0++){
       Wide v=Wide(w.b[0][i0])*(1<<30);
       for(int l=0;l<K;l++)v+=Wide(h[l])*(L(w.b[1+l][i0])+(h[l]<0));
       ans=min(ans,v);
    }
    return ans;
 }
 template<int B> void all(const Graph&g,const Wire(&T)[8][B],Gram& z)const{
    Wide v=constant();
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
       if(i>=g.n)v+=cost(i,j,T[6]);
       else if(j>=g.n)v+=min(cost(i,j,T[6]),cost(i,j,T[7]));
       else {
         int m=0;for(int k=0;k<g.n;k++)m+=int((g.adj[i]>>k)&(g.adj[j]>>k)&1);
         v+=cost(i,j,T[(g.adj[i]>>j)&1?5:min(m,4)]);
       }
    }
    assert(v==z.calc(g,T));
 }
 void sites(const Graph&g,const GroupTable& T,const Domains& D)const{
    const int n=g.n;
    Wide v=constant()+(DEN*1974*(N-n))/100000;
    Wide prices[23][23]{};
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
        if(j>=n&&i<n)continue;
        int s=i>=n?6:((g.adj[i]>>j)&1)?5:min(pop(g.adj[i]&g.adj[j]),4);
        prices[i][j]=cost(i,j,T.rows[s]);
        v+=prices[i][j];
    }
    for(int a=n;a<N;a++){
        Wide best=Wide(1)<<95;
        for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(g.adj[i]>>j&1)
        for(int k=j+1;k<n;k++)if(g.adj[i]&g.adj[j]&(1u<<k)){
            if(max({pop(g.adj[i]),pop(g.adj[j]),pop(g.adj[k])})>=8)continue;
            Wide q=0;
            for(int x:{i,j,k})for(int y:{i,j,k})if(x<y)q+=cost(x,y,T.rows[8])-prices[x][y];
            for(int x=0;x<n;x++){
                int m=((g.adj[x]>>i)&1)+((g.adj[x]>>j)&1)+((g.adj[x]>>k)&1);
                int t=(x==i||x==j||x==k)?7:m==0?0:m==1?9:10;
                q+=cost(x,a,T.rows[t]);
            }
            best=min(best,q);
        }
        v+=best;
    }
    assert(v==D.exact(p,T));
 }
};
int main(int argc,char**argv){
 Model m[5][2];Table tab; GroupTable T;
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab.read("new.table");T.read("strong.gt");
 for(int k=1;k<argc;k++){
  ifstream f(argv[k]);assert(f);string key;int n=0;
  while(n<60&&getline(f,key)){
   Graph G;G.parse(key);Factors F; Packed t;Gram z;
   m[G.n-19][0].predict(G,F);
   assert(pack(F,t)&&z.build(t));Scalar v{t};
   v.all(G,tab.depth2,z);v.all(G,tab.depth4,z);v.all(G,tab.depth5,z);
   if(n<3){Domains DD(G);v.sites(G,T,DD);}
   n++;
  }
  assert(n>0);
  cout<<argv[k]<<" scalar-check PASS "<<n<<" graphs at all depths and "<<min(3,n)<<" grouped bounds"<<endl;
 }
}
