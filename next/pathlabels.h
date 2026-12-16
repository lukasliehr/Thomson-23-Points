#pragma once
#include "screen.h"
// Only call for a complete triangulation with NO insertions. In particular slot 7
// now denotes graph distance four, and must never be treated as a spoke union.
void pathlabels(Graph& g){
 assert(g.n==23);
 for(int i=0;i<23;i++){
   unsigned ball=g.adj[i]|(1u<<i),layers[6]={};
   for(int a=2;a<=5;a++){
      unsigned s=ball;
      for(unsigned n=s;n;n&=n-1)ball|=g.adj[__builtin_ctz(n)];
      layers[a]=ball;
   }
   for(int j=i+1;j<23;j++){
      int id=g.slot[i][j];
      if(id==EDGE)continue;
      unsigned common=g.adj[i]&g.adj[j];
      if(common){
          bool opposite=false;
          for(unsigned n=common;n;n&=n-1)opposite|=bool(common&g.adj[__builtin_ctz(n)]);
          if(!opposite)g.slot[i][j]=1;
      }else{
          int len=3;
          while(len<=5&&!(layers[len]>>j&1))len++;
          int h=0;
          for(unsigned n=g.adj[i];n;n&=n-1)h+=pop(g.adj[__builtin_ctz(n)]&g.adj[j]);
          assert((len>3)==(h==0));
          g.slot[i][j]=(len>=4)?len+3:(h==1?6:0);
      }
   }
 }
}
