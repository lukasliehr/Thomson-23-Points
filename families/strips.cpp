#include <cassert>
#include <algorithm>
#include <array>
#include <bit>
#include <vector>
#include <iostream>
#include <fstream>
#include <set>
#include <string>
#include <ctime>
using namespace std;
constexpr int N=23;using U=unsigned;
struct Graph{
 U a[N]={};
 int path[N]={};
 int cycles=0;
 int link[N][N]{};
 set<array<unsigned char,23>> memo;
 void read(string g){
    assert(g.size()==44&&g[0]=='V');
    for(int j=0,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if(((g[1+k/6]-63)>>(5-k%6))&1) a[i]|=1u<<j,a[j]|=1u<<i;
    int x=0;
    for(int i=0;i<N;i++){
       int z=countr_zero(a[i]),f=z,u=-1,c=0;
       do{
          link[i][z]=c++;U next=a[i]&a[z];assert(popcount(next)==2);
          if(u>=0)next&=~(1u<<u);
          int w=countr_zero(next);u=z;z=w;
       }while(z!=f);
       assert(c==popcount(a[i]));
    }
    bool seen[N]{};int q[N]={0},p=1;
    seen[0]=true;
    for(int i=0;i<p;i++){
       int j=q[i];for(U r=a[j];r;r&=r-1){
          int k=countr_zero(r);if(seen[k])continue;
          U v=a[j]&a[k];int c=countr_zero(v);
          int dj=popcount(a[j]),dk=popcount(a[k]);
          if(((link[j][k]-link[j][c]+dj)%dj==1)==((link[k][j]-link[k][c]+dk)%dk==1)){
             for(U b=a[k];b;b&=b-1){int s=countr_zero(b);link[k][s]=dk-1-link[k][s];}
          }
          seen[k]=true;q[p++]=k;
       }
    }
    assert(p==N);
 }
 void insert(array<int,N> d){
    int sum=0;for(int u:d)sum+=u;
    assert(sum==3*(N-2));
    array<unsigned char,N> opt;opt.fill(255);
    for(int j=0;j<N;j++)if(d[j]==1)for(int sg:{1,-1}){
       bool better=false;
       for(int l=0;l<N;l++){
          int v=d[(j+l*sg+N)%N];
          if(!better&&v>opt[l])break;
          if(v<opt[l])better=true;
          opt[l]=v;
       }
    }
    memo.insert(opt);
 }
 void go(int k,U left){
    if(k==N){
       if(!(a[path[k-1]]&1u)||path[1]>path[k-1])return;
       cycles++;
       array<int,N> A,B;
       for(int i=0;i<N;i++){
          int j=path[i],u=path[(i+1)%N],v=path[(i+N-1)%N],m=popcount(a[j]);
          A[i]=(link[j][u]-link[j][v]+m)%m;B[i]=m-A[i];
       }
       insert(A);insert(B);return;
    }
    int b=path[k-1];
    if(k>1){
       if(!(left&a[0]))return;
       U mask=left|(1u<<b)|1u;
       for(U r=left;r;r&=r-1)if(popcount(mask&a[countr_zero(r)])<2)return;
       U cur=left&-left;
       for(U un=cur;un;){
          int j=countr_zero(un);un&=un-1;U r=left&a[j]&~cur;un|=r;cur|=r;
       }
       if(cur!=left)return;
    }
    for(U r=a[b]&left;r;r&=r-1){
       int j=countr_zero(r);path[k]=j;go(k+1,left&~(1u<<j));
    }
 }
};
int main(){
 int id;string g;double t=clock();
 while(cin>>id>>g){
    Graph G;G.read(g);G.go(1,(1u<<N)-2);
    cout<<id<<" "<<G.cycles<<" "<<G.memo.size()<<" "<<(clock()-t)/CLOCKS_PER_SEC<<endl;
    ofstream s("sets/"+to_string(id));
    for(auto& d:G.memo){for(int i:d)s<<i;s<<'\n';}
 }
}
