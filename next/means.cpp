#include "bonus.h"
#include <iostream>
int main(int argc,char**argv){
 assert(argc>=5);
 int stop=atoi(argv[3]);
 Model m[5][2];GroupTable tab;
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab.read(argv[4]);
 ifstream in(argv[1]);assert(in);ofstream out(argv[2]);assert(out);
 string s;double start=clock();
 long n=0,calls=0,passed=0,stages[5]={};
 int cap=argc>5?atoi(argv[5]):100000000;
 int mask;size_t j;double gap;
 while(n<cap&&(in>>s>>j>>mask>>gap)){
    Graph g;g.parse(s);assert(g.n==22);Factors F;Domains DD(g);
    m[g.n-19][0].predict(g,F);
    assert(j<DD.choices.size()&&mask==DD.choices[j].mask);
    DD.active[0]=1ull<<j;
    GroupOpt opt(DD,tab);opt.convert(F,true);int q=0;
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
    if(q)passed++;else out<<s<<' '<<j<<' '<<mask<<' '<<opt.best<<'\n';
 }
 assert(in.eof()||n==cap);out.close();assert(out);
 printf("sites %ld passed %ld left %ld counts %ld %ld %ld %ld mean calls %.2f mean CPU %.2fus CPU %.4f\n",n,passed,n-passed,stages[1],stages[2],stages[3],stages[4],double(calls)/n,1e6*(clock()-start)/CLOCKS_PER_SEC/max(1L,n),double(clock()-start)/CLOCKS_PER_SEC);
}
