#pragma once
#include "group.h"
struct Entry{
 alignas(32) int32_t cost[56][8];
 float prices[4][96];
};
struct Palette{
 int first;
 L add[6];
 Entry tab[36];
 void read(const char* path){
   ifstream f(path,ios::binary);
   L tmp;assert(f.read((char*)&tmp,sizeof tmp));assert(tmp==4||tmp==5);first=tmp;
   assert(f.read((char*)add,sizeof add));
   for(auto z:add)assert(abs(z)<L(1)<<59);
   for(auto& t:tab){
     assert(f.read((char*)t.cost,sizeof(t.cost)));
     for(auto& row:t.cost)for(int v:row)assert(abs(L(v))<=(1<<28));
     int z=0;for(int n:{24,40,64,96}){
         assert(f.read((char*)t.prices[z],n*4));z++;
     }
   }
   assert(f.peek()==EOF);
 }
 int pair(int d,int e)const{
   int u=clamp(d-first,0,2),v=clamp(e-first,0,2);
   if(u>v)swap(u,v);
   return u*(5-u)/2+v;
 }
};
struct Choice{
 const Entry* E[N][N]{};
 Wide add=0;
 void build(const Graph& g, const Palette& p){
  assert(g.n==23);
  int d[23];
  for(int i=0;i<23;i++){
    d[i]=pop(g.adj[i]);
    add+=p.add[d[i]-3];
  }
  for(int i=0;i<23;i++)for(int j=i+1;j<23;j++)if(g.slot[i][j]==EDGE){
   unsigned t=g.adj[i]&g.adj[j]; assert(pop(t)==2);
   int a=__builtin_ctz(t),b=__builtin_ctz(t&(t-1));
   E[i][j]=p.tab+6*p.pair(d[i],d[j])+p.pair(d[a],d[b]);
  }
 }
};
