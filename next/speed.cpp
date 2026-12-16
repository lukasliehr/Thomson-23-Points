#include "predict.h"
int main(int argc,char**argv){
 Model m[5][2];Table tab[2];
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab[0].read("new.table");tab[1].read("old.table");
 for(int k=1;k<argc;k++){
  ifstream f(argv[k]);assert(f);string key;int n=0,pass[4]={};
  double start=clock();
  for(;getline(f,key);n++){
   Graph G;G.parse(key);
   Factors F;Packed t;
   m[G.n-19][0].predict(G,F);
   if(!pack(F,t))continue;
   Wide v=prove(t,G,tab[0],2);
   if(v>cut)pass[0]++;
   else if(v>cut-DEN/6&&prove(t,G,tab[0],4)>cut)pass[1]++;
   else{m[G.n-19][1].predict(G,F);if(pack(F,t)&&prove(t,G,tab[1],4)>cut)pass[2]++;}
  }
  printf("%s %d => %d %d %d, unresolved %d, %.1fus each\n",argv[k],n,pass[0],pass[1],pass[2],n-pass[0]-pass[1]-pass[2],1e6*(clock()-start)/CLOCKS_PER_SEC/n);fflush(stdout);
 }
}
