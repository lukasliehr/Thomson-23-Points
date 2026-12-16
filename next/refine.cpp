#include "solve.h"
#include <iostream>
int main(int argc,char**argv){
 assert(argc>=4);int stop=atoi(argv[3]);
 int cap=argc>4?atoi(argv[4]):99999999;
 int variant=argc>5?atoi(argv[5]):0;
 Model m[5][2];Table tab;
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab.read("new.table");
 ifstream in(argv[1]);assert(in);ofstream out(argv[2]);assert(out);
 Grid A,B,C;A.build(24);B.build(40);C.build(64);
 string s;long tc[32][8]={};double start=clock();
 long n=0,calls=0,passed=0,stages[5]={};
 while(n<cap&&getline(in,s)){
    Graph g;g.parse(s);Factors F;Relax opt(g,tab);
    m[g.n-19][0].predict(g,F);
    if(variant>0)for(auto& r:opt.prec)r*=float(variant)/100;
    opt.convert(F,true);
    int q=0;
    opt.grid=&A;
    if(opt.solve(F,stop,.001f,-.005))q=1;
    else if(stop>0){
     opt.grid=&B;
     if(opt.solve(F,stop*2,.00021f,-.0017))q=2;
     else{
      opt.grid=&C;
      if(opt.solve(F,stop*3,.00004f,-.00065))q=3;
     }
    }
    n++;calls+=opt.calls;tc[g.defect][0]++;tc[g.defect][q+1]++;stages[q]++;
    if(q)passed++;else out<<s<<'\n';
 }
 assert(in.eof()||n==cap);out.close();assert(out);
 for(int i=0;i<32;i++)if(tc[i][0])cout<<"D "<<i<<' '<<tc[i][0]<<' '<<tc[i][1]<<' '<<tc[i][2]<<' '<<tc[i][3]<<' '<<tc[i][4]<<'\n';
 printf("tested %ld passed %ld left %ld counts %ld %ld %ld mean calls %.2f mean CPU %.2fus CPU %.4f\n",n,passed,n-passed,stages[1],stages[2],stages[3],double(calls)/n,1e6*(clock()-start)/CLOCKS_PER_SEC/n,double(clock()-start)/CLOCKS_PER_SEC);
}
