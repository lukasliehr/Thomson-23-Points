// Discovery only. Enumerate simultaneous substitutions with disjoint triangle pairs.
#include <cstdint>
#include <cstdio>
#include <algorithm>
#include <set>
#include <iostream>
using namespace std;
using U=uint64_t;
struct G {
 unsigned A[23]{};
 void setedge(int a,int b) {A[a]^=1u<<b;A[b]^=1u<<a;}
 U hash() const {
   U col[23],w[23];
   int n4=0,n7=0;
   for(int i=0;i<23;i++){
    int d=__builtin_popcount(A[i]);if(d<4||d>7)return 0;
    n4+=d==4;n7+=d==7;if(n4+n7>1)return 0;
    col[i]=U(d)*0x695a68132e83ed39ULL;
   }
   for(int t=0;t<3;t++){
     for(int i=0;i<23;i++){
        U z=col[i]*0xb6d2fb4533efe375ULL;
        for(unsigned x=A[i];x;x&=x-1)z+=col[__builtin_ctz(x)];
        z^=z>>23;z*=0xa916d0388f2afc79ULL;w[i]=z^(z>>27);
     }
     copy(w,w+23,col);
   }
   U s=0;for(U a:col)s+=a;return s;
 }
};
G base;U deny[63];int a[63],b[63],c[63],d[63];set<U> targets;
void toggle(int e) {base.setedge(a[e],b[e]);base.setedge(c[e],d[e]);}
void rec(U wait,U use,int more) {
 U h=base.hash();
 if(h&&targets.count(h))cout<<use<<'\n';
 if(!more)return;
 while(wait){
   int i=__builtin_ctzll(wait);wait&=wait-1;
   toggle(i);rec(wait&~deny[i],use|(1ULL<<i),more-1);toggle(i);
 }
}
int main(int argc,char**argv){
 for(int i=0;i<63;i++){cin>>a[i]>>b[i]>>c[i]>>d[i];base.setedge(a[i],b[i]);}
 for(int i=0;i<63;i++)for(int j=0;j<63;j++){
    unsigned p=(1u<<a[i])|(1u<<b[i]),q=(1u<<c[i])|(1u<<d[i]),r=(1u<<a[j])|(1u<<b[j]),s=(1u<<c[j])|(1u<<d[j]);
    if((!(r&~(p|q)) && r!=q)||q==s)deny[i]|=1ULL<<j;
 }
 int id;
 while(cin>>id){G g;for(auto &u:g.A)cin>>u;targets.insert(g.hash());}
 int e=atoi(argv[1]);if(e<0){rec((1ULL<<63)-1,0,atoi(argv[2]));return 0;}toggle(e);rec(((1ULL<<63)-1)&~deny[e],1ULL<<e,atoi(argv[2])-1);
}
