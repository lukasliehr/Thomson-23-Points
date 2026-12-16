#include "predict.h"
#include <iostream>
using namespace std;
// Full core filter. New Gram matrices for each input graph need no stored factors.
int main(int argc,char**argv){
 assert(argc>=3);
 Model m[5][2];Table tab;
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab.read("new.table");
 ifstream filein;
 if(string(argv[1])!="-")filein.open(argv[1]);
 istream& in=string(argv[1])=="-"?cin:filein;
 assert(in);
 ofstream out(argv[2],ios::binary); assert(out);
 string key;
 L count=0,passed=0,depths[3]={};L tc[6][32][2]={};
 Wide minmargin=DEN*500;
 double tm=clock();
 while(getline(in,key)){
   Graph G;G.parse(key);
   Factors F;Packed t;Gram z;
   m[G.n-19][0].predict(G,F);
   Wide v=0;int d=0;
   if(pack(F,t)&&z.build(t)){
     v=z.calc(G,tab.depth2);
     if(v<=cut&&v>cut-DEN/6){d=1;v=z.calc(G,tab.depth4);}
     if(v<=cut&&v>cut-DEN/100){d=2;v=z.calc(G,tab.depth5);}
   }
   assert(G.defect>=0&&G.defect<32);
   tc[G.n-19][G.defect][v>cut]++;
   if(v>cut){passed++;depths[d]++;minmargin=min(minmargin,v-cut);}
   else out<<key<<'\n';
   count++;
 }
 out.close();assert(out&&in.eof()&&!in.bad()&&count>0);
 for(int i=0;i<5;i++)for(int j=0;j<32;j++){
   auto&a=tc[i][j];if(a[0]+a[1])cout<<"D "<<i+19<<" "<<j<<" "<<a[0]+a[1]<<" "<<a[0]<<'\n';
 }
 printf("total %ld left %ld counts %ld %ld %ld worst %.10g CPU %.4f\n",long(count),long(count-passed),long(depths[0]),long(depths[1]),long(depths[2]),double(minmargin-1)/double(DEN),double(clock()-tm)/CLOCKS_PER_SEC);
}
