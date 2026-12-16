#include "split.h"
#include <iostream>
struct Tree {
 const Graph& g;
 const GroupTable& tab;
 Tagged D;
 int maxnodes,mode;
 int nodes=0,depth=0,leaves=0,calls=0;
 double rootgap=0,failgap=0;
 Tree(const Graph& G,const GroupTable& t,const Palette& P,int maxn,int mode):g(G),tab(t),D(G,P),maxnodes(maxn),mode(mode){}
 pair<int,int> select(const Factors& V,int level){
   int id=-1,split=0;
   double best=-1;
   for(int p=0;p<D.num;p++){
     auto [i,j,slot]=D.pairs[p];if(D.u[p]<=D.l[p]+1)continue;
     double w[6]={};
     for(int k=0;k<6;k++)for(int l=0;l<24;l++)w[k]+=V.x[k][l][i]*V.x[k][l][j];
     auto&t=tab.P[3][slot].t;
     double y[96],x[96],z=-1.e6;
     for(int b=0;b<96;b++){
         x[b]=.5*t[b][1];if(x[b]<D.low[p]||x[b]>D.upper[p]){y[b]=-1.e8;continue;}
         double v=slot==EDGE?D.colors.E[i][j]->prices[3][b]:t[b][0];
         for(int k=0;k<6;k++)v+=w[k]*t[b][1+k];
         y[b]=v;z=max(z,v);
     }
     double tau=mode&4?.00035:.000075;
     double r0=0,r1=0,r2=0;
     for(int b=0;b<96;b++)if(y[b]>z-tau*13){
         double c=exp((y[b]-z)/tau);r0+=c;r1+=c*x[b];r2+=c*x[b]*x[b];
     }
     if(r0<=0)continue;
     double a=r1/r0,var=r2/r0-a*a;
     double score=var*(slot==EDGE?(mode&1?35.:6.):1.);
     int s=clamp(int(round(D.l[p]+(D.u[p]-D.l[p])*(sqrt(2-2*a)-sqrt(2-2*D.upper[p]))/(sqrt(2-2*D.low[p])-sqrt(2-2*D.upper[p])))),D.l[p]+1,D.u[p]-1);
     if(mode&2){
         double b0=sqrt(2-2*D.upper[p]),b1=sqrt(2-2*D.low[p]);
         double bcut=b0+(b1-b0)*(s-D.l[p])/(D.u[p]-D.l[p]);
         double v=1-.5*bcut*bcut;
         double left=1.,right=1.;
         for(int b=0;b<96;b++)if(x[b]<v)left=min(left,z-y[b]);else right=min(right,z-y[b]);
         score*=1+10*(left+right);
     }
     if(score>best){best=score;id=p;split=s;}
   }
   return {id,split};
 }
 bool rec(const Factors& X,int level){
   if(nodes>=maxnodes||level>=52)return false;
   nodes++;depth=max(level,depth);
   Factors F=X;ColorOpt opt(D,tab);
   int a=level?16:56;
   opt.grid=level?1:0;
   int done=opt.solve(F,a,level?.00011f:.0008f,level?-.00175f:-.0045f);
   if(!done){
      opt.grid=level?2:1;
      done=opt.solve(F,level?36:105,level?.000034f:.00017f,level?-.00073f:-.0015f);
   }
   if(!done){
      opt.grid=level?3:2;
      done=opt.solve(F,level?56:190,level?.000013f:.000033f,level?-.00028f:-.00053f);
   }
   if(!done&&!level){opt.grid=3;done=opt.solve(F,160,.000011f,-.00028f);}
   calls+=opt.calls;
   if(done){leaves++;return true;}
   if(!level)rootgap=opt.best;
   failgap=opt.best;
   if(nodes+2>maxnodes)return false;
   Factors V=F;opt.convert(V,false);
   auto [p,s]=select(V,level);if(p<0)return false;
   int l=D.l[p],u=D.u[p];
   D.interval(p,l,s);
   if(!rec(F,level+1)){D.interval(p,l,u);return false;}
   D.interval(p,s,u);
   bool ok=rec(F,level+1);
   D.interval(p,l,u);
   return ok;
 }
};
int main(int argc,char**argv){
 assert(argc>=7);
 Model m[5][2];GroupTable tab; Palette P;
 P.read(argv[4]);tab.read("paths.gt");
 ifstream file("weights.bin",ios::binary);assert(file.read((char*)m,sizeof m));
 ifstream in(argv[1]);assert(in);ofstream out(argv[2]);assert(out);
 string s;double start=clock();
 long n=0,calls=0,visited=0,passed=0,leaves=0;
 while(n<atoi(argv[6])&&getline(in,s)){
    Graph g;g.parse(s);pathlabels(g);Factors F;Tree a(g,tab,P,atoi(argv[3]),atoi(argv[5]));
    m[g.n-19][0].predict(g,F);ColorOpt opt(a.D,tab);opt.convert(F,true);
    bool ok=a.rec(F,0);visited+=a.nodes;calls+=a.calls;n++;
    if(ok){passed++;leaves+=a.leaves;}else out<<s<<'\n';
    if(argc>7)cout<<n<<" "<<ok<<" "<<a.nodes<<" "<<a.leaves<<" "<<a.depth<<" "<<a.rootgap<<" "<<a.failgap<<" "<<a.calls<<endl;
 }
 out.close();assert(out);
 printf("tested %ld passed %ld left %ld visited %ld positive leaves %ld mean calls %.2f mean CPU %.2fus CPU %.4f\n",n,passed,n-passed,visited,leaves,double(calls)/n,1e6*(clock()-start)/CLOCKS_PER_SEC/max(1L,n),double(clock()-start)/CLOCKS_PER_SEC);
}
