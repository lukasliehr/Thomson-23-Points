#pragma once
#include "solve.h"
struct GroupTable{
 Wire rows[11][56];Points P[4][11];
 void read(const char* path){
   ifstream f(path,ios::binary);
   assert(f.read((char*)rows,sizeof(rows)));
   for(auto& cls:rows)for(auto& t:cls)for(auto& row:t.b)for(int x:row)assert(abs(L(x))<=(1<<28));
   int i=0;
   for(int b:{24,40,64,96}){
      for(auto& p:P[i])assert(f.read((char*)p.t,b*7*sizeof(float)));
      i++;
   }
   assert(f.peek()==EOF);
 }
};
struct Bound{
 int a,b,id;
};
struct Site{
 int mask;
 int rim[3];
 int p[N][4];
};
constexpr int S0=0,S1=1,S2=2, EDGE=5, OUTER=6, SPOKE=7,RIM=8, CLOSE=9,OPP=10;
struct Domains{
 const Graph& g;
 int num=0;
 int start[12]{};
 Bound pairs[768];
 int index[N][N][11];
 vector<int> primary;
 vector<Site> choices;
 uint64_t active[4]={~0ull,~0ull,~0ull,~0ull};
 int n;
 Domains(const Graph& G):g(G),n(g.n){
  for(int id=0;id<11;id++){
   start[id]=num;
   for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
     int s=g.slot[i][j];
     bool main=(s==id);
     bool take=main;
     if(s==EDGE&&n<N&&id==RIM)take=true;
     if(s==7){take=id==SPOKE||id==0||id==CLOSE||id==OPP;main=false;}
     if(!take)continue;
     pairs[num]={i,j,id};
     index[i][j][id]=index[j][i][id]=num;
     if(main)primary.push_back(num);
     num++;
   }
  }
  start[11]=num;assert(num<768);
  if(n==N)return;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(G.slot[i][j]==EDGE)
  for(int k=j+1;k<n;k++)if(G.slot[i][k]==EDGE&&G.slot[j][k]==EDGE){
    if(max({pop(G.adj[i]),pop(G.adj[j]),pop(G.adj[k])})>=8)continue;
    Site s{};
    s.mask=(1u<<i)|(1u<<j)|(1u<<k);
    s.rim[0]=index[i][j][EDGE];s.rim[1]=index[i][k][EDGE];s.rim[2]=index[j][k][EDGE];
    for(int u=0;u<n;u++){
       int c=pop(G.adj[u]&s.mask);
       int id=(s.mask>>u)&1?SPOKE:c==0?0:c==1?CLOSE:OPP;
       for(int a=n;a<N;a++)s.p[u][a-n]=index[u][a][id];
    }
    choices.push_back(s);
  }
  assert(choices.size()<=40);
 }
 template<class Num> Num site(const Site&s,int a,const Num* c)const{
   Num z=0;
   for(int p:s.rim){
      auto r=pairs[p];z+=c[index[r.a][r.b][RIM]]-c[p];
   }
   for(int j=0;j<n;j++)z+=c[s.p[j][a-n]];
   return z;
 }
 Wide exact(const Packed& F,const GroupTable&tab)const {
    Gram z;
    if(!z.build(F))return 0;
    Wide total=0;
    for(int l=0;l<K;l++)for(int i=0;i<N;i++)total-=Wide(z.g[l][i][i])*(1<<26);
    Wide c[768];
    for(int p=0;p<num;p++){
       auto [i,j,id]=pairs[p];
       __m512i h[K];L loss=0;
       for(int l=0;l<K;l++){
          int v=z.g[l][i][j];h[l]=_mm512_set1_epi32(v);loss+=min(v,0);
       }
       auto low=_mm512_set1_epi64(INT64_MAX);
       for(auto& w:tab.rows[id]){
           auto y=_mm512_slli_epi64(_mm512_cvtepi32_epi64(_mm256_load_si256((__m256i*)w.b[0])),30);
           for(int l=0;l<K;l++)y=_mm512_add_epi64(y,_mm512_mul_epi32(h[l],_mm512_cvtepi32_epi64(_mm256_load_si256((__m256i*)w.b[l+1]))));
           low=_mm512_min_epi64(low,y);
       }
       c[p]=Wide(_mm512_reduce_min_epi64(low))+loss;
    }
    for(int id:primary)total+=c[id];
    for(int a=n;a<N;a++){
       Wide score=Wide(1)<<95;
       for(size_t i=0;i<choices.size();i++)if(active[a-n]>>i&1)
          score=min(score,site(choices[i],a,c));
       total+=score;
    }
    return total;
 }
};
struct GroupOpt{
 const Domains& dom;
 int grid=0;
 const Graph& graph;
 const GroupTable& table;
 Packed packed;
 float mu=0,threshold=0,best=5.f;
 int calls=0,proved=0;
 Wide floor=0;
 float prec[K]={.047f,.057f,.08f,.106f,.18f,.31f};
 GroupOpt(const Domains& data,const GroupTable&t):dom(data),graph(data.g),table(t){}
 void convert(Factors& x, bool reverse){
   for(int l=0;l<K;l++){
    float s=reverse?1/prec[l]:prec[l];
    for(float&v:x.x[l][0])v*=s;
   }
 }
 double evaluate(const Factors&x, Factors&grad){
   ++calls;
   Factors F=x;convert(F,false);
   Factors Z,D;
   double val=203.930190663;
   for(int l=0;l<K;l++){
    alignas(64) float A[24][32]{};
    for(int i=0;i<24;i++)for(int j=0;j<N;j++)A[j][i]=F.x[l][i][j];
    gemm(A,F.x[l],Z.x[l]);
    for(int i=0;i<N;i++){val+=Z.x[l][i][i];D.x[l][i][i]=2;}
   }
   double bound=val;
   int n=grid==0?24:grid==1?40:grid==2?64:96;
   float coefs[768][K];double cost[768], exactcost[768];
   double use[768]={};
   for(int s=0;s<11;s++){
    int count=dom.start[s+1]-dom.start[s]; const auto* T=table.P[grid][s].t;
    for(int base=0;base<count;base+=16){
      alignas(64) float co[K][16]{};
      int offset=dom.start[s]+base;const auto* ids=dom.pairs+offset;
      for(int l=0;l<K;l++)for(int j=0;j<min(16,count-base);j++)co[l][j]=Z.x[l][ids[j].a][ids[j].b];
      v16 r[K],Y[MAXG],best0=vec(-1e10f);
      for(int l=0;l<K;l++)r[l]=_mm512_load_ps(co[l]);
      for(int j=0;j<n;j++){
         auto a=vec(T[j][0]);
         for(int l=0;l<K;l++)a+=r[l]*vec(T[j][1+l]);
         Y[j]=a;best0=_mm512_max_ps(best0,a);
      }

      v16 shift=best0-vec(mu);
      for(int it=0;it<5;it++){
        v16 sum=vec(-mu),ct=vec(0);
        for(int j=0;j<n;j++){
          v16 v=Y[j]-shift;
          sum+=_mm512_max_ps(v,vec(0));
          ct=_mm512_mask_add_ps(ct,_mm512_cmp_ps_mask(v,vec(0),_CMP_GT_OQ),ct,vec(1));
        }
        shift+=sum/_mm512_max_ps(ct,vec(1));
      }
      v16 sum=vec(0),move=vec(0),H[K];
      for(int l=0;l<K;l++)H[l]=vec(0);
      for(int j=0;j<n;j++){
        v16 u=_mm512_max_ps(Y[j]-shift,vec(0));
        if(!_mm512_cmp_ps_mask(u,vec(0),_CMP_GT_OQ))continue;
        sum+=u;move+=u*u;
        for(int l=0;l<K;l++)H[l]+=u*vec(T[j][l+1]);
      }
      v16 inv=vec(1)/_mm512_max_ps(sum,vec(1e-10f));

      alignas(64) float B[16],V[16];
      _mm512_store_ps(B,best0);_mm512_store_ps(V,shift+vec(.5f)*move*inv);
      for(int l=0;l<K;l++)_mm512_store_ps(co[l],H[l]*inv);
      for(int j=0;j<min(16,count-base);j++){
         int id=offset+j;
         cost[id]=V[j];exactcost[id]=B[j];
         for(int l=0;l<K;l++)coefs[id][l]=co[l][j];
      }
    }
   }
   for(int r:dom.primary){
      use[r]=1;val+=cost[r];bound+=exactcost[r];
   }
   for(int i=graph.n;i<N;i++){
     double mx=-1e30,ex=-1e30,r[42],total=0;
     int k=0;
     int pos[42];
     for(size_t j=0;j<dom.choices.size();j++)if(dom.active[i-graph.n]>>j&1){
        auto& site=dom.choices[j];
        pos[k]=int(j);
        double t=dom.site(site,i,cost);
        r[k++]=t;mx=max(mx,t);ex=max(ex,dom.site(site,i,exactcost));
     }
     if(!k)break;
     double tau=mu*2.5;
     for(int j=0;j<k;j++){r[j]=exp((r[j]-mx)/tau);total+=r[j];}
     val+=mx+log(total)*tau;bound+=ex;
     for(int j=0;j<k;j++){
        auto& site=dom.choices[pos[j]];
        double w=r[j]/total;
        for(int p:site.rim){
           auto h=dom.pairs[p];use[p]-=w;use[dom.index[h.a][h.b][RIM]]+=w;
        }
        for(int v=0;v<graph.n;v++)use[site.p[v][i-graph.n]]+=w;
     }
   }
   for(int p=0;p<dom.num;p++){
     auto [i,j,id]=dom.pairs[p];
     for(int l=0;l<K;l++){
       D.x[l][i][j]+=coefs[p][l]*float(use[p]);D.x[l][j][i]=D.x[l][i][j];
     }
   }
   if(bound<best){
      best=bound;
      if(best<threshold&&pack(F,packed)){
          floor=dom.exact(packed,table);

          if(floor>cut){proved=calls;return val;}
          threshold=best-float(max(.0002,.7*double(cut-floor)/double(DEN)));
      }
   }
   for(int l=0;l<K;l++)gemm(F.x[l],D.x[l],grad.x[l]);
   convert(grad,false);
   return val;
 }
 struct Hist {Factors s,y;float a=0,rho=0;};
 int solve(Factors& x,int iters,float smoothing,float stop){
    constexpr int M=5;
    Hist h[M];int end=0;
    mu=smoothing;
    threshold=stop;best=5;
    Factors g,u,w,y;
    double v=evaluate(x,g);
    float rate=.003f;
    if(proved)return proved;
    for(int it=0;it<iters;it++){
      u=g;int n0=max(end-M,0);
      for(int i=end;i>n0;i--){
          Hist& p=h[(i-1)%M];p.a=p.rho*dot(p.s,u);axpy(u,p.y,-p.a);
      }
      scale(u,rate);
      for(int i=n0;i<end;i++){
          Hist& p=h[i%M];axpy(u,p.s,p.a-p.rho*dot(p.y,u));
      }
      float dn=dot(u,g),step=1;
      double z;
      for(int k=0;k<9;k++){
         y=x;axpy(y,u,-step);
         z=evaluate(y,w);
         if(proved)return proved;
         if(z<=v-.0001*step*dn+3e-6)break;
         step*=max(.10,std::min(.45,.5*step*dn/(z-v+step*dn)));
      }
      auto& p=h[end%M];
      diff(p.s,y,x);diff(p.y,w,g);
      float sy=dot(p.s,p.y);
      if(sy>1e-15){
          p.rho=1/sy;end++;rate=sy/dot(p.y,p.y);
      }else end=0;
      v=z;x=y;g=w;
    }
    return 0;
 }
};
