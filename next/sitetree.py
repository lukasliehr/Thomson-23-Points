"""Generate the insertion-fixed version of the chord subdivision code."""
from pathlib import Path
src=Path('split.h').read_text()
a=src.index('struct Tagged{')
b=src.index(' Wide exact(')
pre='''#include "group.h"
struct Tagged{
 const Graph& g;
 int num=0;
 int start[12]{};
 Bound pairs[256];
 vector<int> primary;
 int n=23;
 int l[256]={}, u[256]={};
 float low[256],upper[256];
 void interval(int p,int left,int right){
    assert(p>=0&&p<num&&left>=0&&right<=8&&left<right);
    l[p]=left;u[p]=right;
    int id=pairs[p].id;
    float start0[]={-1,2*.3122*.3122-1,4*.3122*.3122/1.808-1,6*.3122*.3122/2.616-1,8*.3122*.3122/3.424-1,.3122,-1,.680,.358,-.49,-.49};
    float end0[]={.105,.460,.530,.530,.530,.808,.460,.808,.516,.460,.517};
    float a=sqrtf(2-2*end0[id]),b=sqrtf(2-2*start0[id]);
    float x=(b-a)/8;
    low[p]=1-.5f*powf(a+right*x,2)-.00001f;upper[p]=1-.5f*powf(a+left*x,2)+.00001f;
 }
 Tagged(const Graph& G,int mask):g(G){
  assert(g.n==22 && pop(mask)==3 && unsigned(mask)<(1u<<22));
  for(int id=0;id<11;id++){
   start[id]=num;
   for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
     int s=g.slot[i][j];
     if(j==22){
        int c=pop(g.adj[i]&mask);
        s=(mask>>i)&1?SPOKE:c==0?0:c==1?CLOSE:OPP;
     }else if(((mask>>i)&(mask>>j)&1)!=0){
         assert(s==EDGE);s=RIM;
     }
     if(s==id){primary.push_back(num);pairs[num++]={i,j,id};}
   }
  }
  start[11]=num;
  assert(num==253&&primary.size()==253);
  for(int p=0;p<num;p++)interval(p,0,8);
 }
'''
s=pre+src[b:]
s=s.replace('Wide total=colors.add;','Wide total=DEN*1974/100000;')
s=s.replace('auto* term=id==EDGE?colors.E[i][j]->cost[row]:w.b[0];row++;','auto* term=w.b[0];row++;')
s=s[:s.index('    for(int a=n;a<N;a++){')]+s[s.index('    return total;'):]
s=s.replace('203.930190663-double(dom.colors.add)/double(DEN)','203.930190663-.01974')
s=s[:s.index('         if(s==EDGE){')]+s[s.index('         for(int l=0;l<K;l++)a+=r[l]'):]
s=s[:s.index('   for(int i=graph.n;i<N;i++){')]+s[s.index('   for(int p=0;p<dom.num;p++){'):]
p=Path('tree.cpp').read_text().replace('#include "split.h"','')
p=p.replace('const Palette& P','int P').replace('slot==EDGE?D.colors.E[i][j]->prices[3][b]:t[b][0]','t[b][0]')
p=p.replace('GroupTable tab; Palette P;', 'GroupTable tab; int P;').replace('P.read(argv[4]);tab.read("paths.gt")','assert(string(argv[4])=="strong.gt");tab.read(argv[4])')
p=p.replace('while(n<atoi(argv[6])&&getline(in,s))','int j; double gap;while(n<atoi(argv[6])&&(in>>s>>j>>P>>gap))')
p=p.replace('g.parse(s);pathlabels(g);Factors','g.parse(s);Factors').replace('m[g.n-19][0]', 'm[3][0]')
p=p.replace("out<<s<<'\\n'", "out<<s<<' '<<j<<' '<<P<<' '<<gap<<'\\n'")
Path('sitetree.cpp').write_text(s+'\n'+p)
