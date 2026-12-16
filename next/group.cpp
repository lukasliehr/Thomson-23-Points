#include "group.h"
#include <iostream>
int main(int argc,char**argv){
 assert(argc>=5);int stop=atoi(argv[3]);
 int cap=argc>5?atoi(argv[5]):99999999;
 Model m[5][2];GroupTable tab;
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab.read(argv[4]);
 ifstream in(argv[1]);assert(in);ofstream out(argv[2]);assert(out);
 string s;long tc[32][8]={};double start=clock();
 long n=0,calls=0,passed=0,stages[5]={};
 vector<float> worst;
 while(n<cap&&getline(in,s)){
    Graph g;g.parse(s);Factors F;Domains DD(g);GroupOpt opt(DD,tab);
    m[g.n-19][0].predict(g,F);
    opt.convert(F,true);int q=0;
    opt.grid=0;
    if(g.n<23&&DD.choices.empty())q=1;
    else if(opt.solve(F,stop,.0008f,-.0045f))q=1;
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
    n++;calls+=opt.calls;tc[g.defect][0]++;tc[g.defect][q+1]++;stages[q]++;
    if(q)passed++;else{out<<s<<'\n';worst.push_back(opt.best);}
 }
 assert(in.eof()||n==cap);out.close();assert(out);
 for(int i=0;i<32;i++)if(tc[i][0])cout<<"D "<<i<<' '<<tc[i][0]<<' '<<tc[i][1]<<' '<<tc[i][2]<<' '<<tc[i][3]<<' '<<tc[i][4]<<' '<<tc[i][5]<<'\n';
 sort(worst.begin(),worst.end());
 if(worst.size())cout<<"open proposal losses "<<worst.front()<<" "<<worst[worst.size()/2]<<" "<<worst.back()<<"\n";
 printf("tested %ld passed %ld left %ld counts %ld %ld %ld %ld mean calls %.2f mean CPU %.2fus CPU %.4f\n",n,passed,n-passed,stages[1],stages[2],stages[3],stages[4],double(calls)/n,1e6*(clock()-start)/CLOCKS_PER_SEC/max(1L,n),double(clock()-start)/CLOCKS_PER_SEC);
}
