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
 int nxt[23][23][2][8]{};
 void build(){
   for(int i=0;i<N;i++)for(U s=a[i];s;s&=s-1){
     int j=countr_zero(s),d=popcount(a[i]);
     for(U r=a[i];r;r&=r-1){
       int b=countr_zero(r),v=(link[i][b]-link[i][j]+d)%d;
       if(v){nxt[j][i][0][v]=b+1;nxt[j][i][1][d-v]=b+1;}
     }
   }
 }
 int check(const string& code){
   int Z[N];for(int i=0;i<N;i++)Z[i]=code[i]-'0';
   int start=max_element(Z,Z+N)-Z;
   for(int i=0;i<N;i++){
     if(popcount(a[i])<=Z[start])continue;
     for(U s=a[i];s;s&=s-1)for(int side=0;side<2;side++){
       int j=countr_zero(s),z=i,p=j;
       U mask=(1u<<z)|(1u<<p);
       path[(start+22)%N]=p;path[start]=z;
       int k=0;
       for(;k<21;k++){
         int v=nxt[p][z][side][Z[(start+k)%N]]-1;
         if(v<0||(mask>>v&1))break;
         mask|=1u<<v;p=z;z=v;path[(start+k+1)%N]=z;
       }
       if(k==21&&nxt[p][z][side][Z[(start+21)%N]]==j+1&&nxt[z][j][side][Z[(start+22)%N]]==i+1)return 1;
     }
   }
   return 0;
 }
};
int main(int argc,char**argv){
 ifstream f(argv[1]);string t;
 vector<string> W;
 while(f>>t)W.push_back(t);
 int id;string g;double t0=clock();
 while(cin>>id>>g){
    Graph G;G.read(g);G.build();
    vector<string> Y;
    for(const auto& z:W)if(G.check(z))Y.push_back(z);
    cout<<id<<" "<<Y.size()<<" "<<(clock()-t0)/CLOCKS_PER_SEC<<endl;
    if(Y.empty())break;
    W.swap(Y);
    ofstream s("current");
    for(auto& d:W)s<<d<<'\n';
 }
}
