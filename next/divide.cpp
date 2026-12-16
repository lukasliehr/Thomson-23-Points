#include "group.h"
#include <iostream>
using U=uint64_t;
struct Split{
 const Graph& g;
 const GroupTable& tab;
 Domains D;
 Factors init;
 U compatible[42]{},nearest[42]{};
 long visited=0,passed=0,forced=0,calls=0;
 int depth=0,effort;
 Split(const Graph&G,const GroupTable&data,const Model& M,int s):g(G),tab(data),D(G),effort(s){
   assert(G.n<23);
   M.predict(g,init);
   for(size_t i=0;i<D.choices.size();i++)for(size_t j=0;j<D.choices.size();j++){
      int meet=pop(D.choices[i].mask&D.choices[j].mask);
      if(meet<=1)compatible[i]|=1ull<<j;
      if(meet>=1)nearest[i]|=1ull<<j;
   }
 }
 U filter(U H){
    U a=0;
    for(U t=H;t;t&=t-1)a|=compatible[__builtin_ctzll(t)];
    return a;
 }
 U bisect(U H){
   int cnt=__builtin_popcountll(H)/2;
   U out=0,possible=0;
   for(int j=0;j<cnt;j++){
      U left=H&~out;
      if(left&possible)left&=possible;
      int key=__builtin_ctzll(left);
      out|=1ull<<key;possible|=nearest[key];
   }
   assert(out && (H^out));return out;
 }
 bool rec(int p, U H,U R,int level){
    // Slots before p are fixed. Slot p lies in H, and all later slots
    // are interchangeable in R. H is always contained in R.
    depth=max(depth,level);
    assert(level<100&&p>=0&&p<N-g.n&&(H&~R)==0);
    if(!H||__builtin_popcountll(R)<N-g.n-p){++forced;return true;}
    U others=R&filter(H);
    if(__builtin_popcountll(others)<N-g.n-p-1){++forced;return true;}
    D.active[p]=H;
    for(int j=p+1;j<N-g.n;j++)D.active[j]=others;
    visited++;
    Factors F=init;
    GroupOpt opt(D,tab);
    opt.convert(F,true);int len=__builtin_popcountll(H);
    int q=len>1?effort:effort*2;
    opt.grid=0;
    int a=opt.solve(F,q,.0008f,-.0045f);
    if(!a){opt.grid=1;a=opt.solve(F,q*2,.00018f,-.00165f);}
    if(!a&&len==1){opt.grid=2;a=opt.solve(F,4*q,.00004f,-.00066f);}
    calls+=opt.calls;
    if(a){passed++;return true;}
    if(len==1){
       if(p+1==N-g.n)return false;
       return rec(p+1,others,others,level+1);
    }
    U subset=bisect(H);
    if(!rec(p,subset,R,level+1))return false;
    return rec(p,H^subset,R^subset,level+1);
 }
 bool go(){
   U R=(1ull<<D.choices.size())-1;
   return rec(0,R,R,0);
 }
};
int main(int argc,char**argv){
 assert(argc>=5);
 Model m[5][2];GroupTable tab;
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 tab.read(argv[4]);
 ifstream in(argv[1]);assert(in);ofstream out(argv[2]);assert(out);
 string s;double start=clock();
 long n=0,calls=0,closed=0,tests=0,leaves=0,forced=0;int depth=0;
 while(getline(in,s)){
    Graph g;g.parse(s);
    Split z(g,tab,m[g.n-19][0],atoi(argv[3]));
    bool yes=z.go();
    ++n;
    if(yes){closed++;leaves+=z.passed;forced+=z.forced;}
    else out<<s<<'\n';
    depth=max(depth,z.depth);calls+=z.calls;tests+=z.visited;
    if(n%100==0)printf("progress %ld closed %ld seconds %.2f\n",n,closed,double(clock()-start)/CLOCKS_PER_SEC),fflush(stdout);
 }
 assert(in.eof());out.close();assert(out);
 printf("tested %ld closed %ld left %ld nodes %ld positive leaves %ld empty %ld maxdepth %d calls %ld CPU %.4f\n",n,closed,n-closed,tests,leaves,forced,depth,calls,double(clock()-start)/CLOCKS_PER_SEC);
}
