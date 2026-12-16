#include "group.h"
#include <iostream>
// Queue of exact site problems for one insertion.
int main(int argc,char**argv){
 assert(argc>=5);
 int stop=atoi(argv[3]);
 Model m[5][2];GroupTable tab;
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab.read(argv[4]);
 ifstream in(argv[1]);assert(in);ofstream out(argv[2]);assert(out);
 string s;double start=clock();
 long n=0,calls=0,passed=0,stages[5]={},ng=0,nopen=0;
 int cap=argc>5?atoi(argv[5]):100000000;
 while(ng<cap&&getline(in,s)){
    Graph g;g.parse(s);assert(g.n==22);Factors init;Domains DD(g);
    m[g.n-19][0].predict(g,init);++ng;
    int opened=0;
    for(size_t j=0;j<DD.choices.size();j++){
      DD.active[0]=1ull<<j;
      GroupOpt opt(DD,tab);Factors F=init;
      opt.convert(F,true);int q=0;
      opt.grid=0;
      if(opt.solve(F,stop,.0008f,-.0045f))q=1;
      else if(stop>0){
       opt.grid=1;
       if(opt.solve(F,stop*2,.00018f,-.00165f))q=2;
       else{
        opt.grid=2;
        if(opt.solve(F,stop*3,.00004f,-.00066f))q=3;
        else if(stop>=70){
         opt.grid=3;
         if(opt.solve(F,stop*4,.000012f,-.00035f))q=4;
        }
       }
      }
      n++;calls+=opt.calls;stages[q]++;
      if(q)passed++;else{out<<s<<' '<<j<<' '<<DD.choices[j].mask<<' '<<opt.best<<'\n';opened++;}
    }
    if(opened)nopen++;
 }
 assert(in.eof()||ng>=cap);out.close();assert(out);
 printf("maps %ld open %ld sites %ld passed %ld left %ld counts %ld %ld %ld %ld mean calls %.2f mean CPU %.2fus CPU %.4f\n",ng,nopen,n,passed,n-passed,stages[1],stages[2],stages[3],stages[4],double(calls)/n,1e6*(clock()-start)/CLOCKS_PER_SEC/max(1L,n),double(clock()-start)/CLOCKS_PER_SEC);
}
