#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <ctime>
#include <string>
#include <immintrin.h>
#include <vector>
#include <fstream>
#include <stdexcept>
#ifdef NDEBUG
#error Please enable assertions
#endif
using namespace std;
constexpr int N=23,K=6,Q=1<<30;
using L=int64_t;
using Wide=__int128;
inline int pop(unsigned a){return __builtin_popcount(a);}
struct Graph{
 unsigned adj[23]={};
 int n=0,defect=0;
 uint8_t slot[N][N]{};
 void parse(const string& s){
    n=s.at(0)-63;
    assert(19<=n && n<=23 && s.size()==size_t(1+(n*(n-1)/2+5)/6));
    for(auto c:s)assert(63<=c && c<=126);
    for(int j=0,k=0;j<n;j++)for(int i=0;i<j;i++,k++){
       if(((s[1+k/6]-63)>>(5-k%6))&1) {adj[i]|=1u<<j;adj[j]|=1u<<i;}
    }
    int total=0;
    for(int i=0;i<n;i++){
       int d=pop(adj[i]);assert(d>=4&&d<=8);defect+=(d==4)+max(0,d-6);
       total+=d;
    }
    assert(total==6*n-12);
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
       int e=(adj[i]>>j)&1, c=pop(adj[i]&adj[j]);
       assert(!e||c==2);
       slot[i][j]=(i>=n?6:j>=n?7:e?5:min(c,4));
    }
 }
};
struct alignas(64) Factors{
 float x[K][24][32]={};
};
struct alignas(64) Packed{
 int16_t v[K][24][N];
};
struct alignas(64) Block{int32_t b[7][8];};
static_assert(sizeof(Block)==256);
struct alignas(32) Wire{int32_t b[7][8];};
static_assert(sizeof(Wire)==224);
struct alignas(64) Table{
 Wire depth2[8][7],depth4[8][28],depth5[8][56];
 void read(const char* filename){
   ifstream f(filename,ios::binary);
   assert(f.read((char*)this,sizeof(Table))&&f.peek()==EOF);
   for(auto T:{&depth2[0][0],&depth4[0][0],&depth5[0][0]}) (void)T;
   auto scan=[](auto& S){for(auto& C:S)for(auto& b:C)for(auto& z:b.b)for(int v:z)assert(-(1<<28)<=v&&v<=(1<<28));};
   scan(depth2);scan(depth4);scan(depth5);
 }
};
static_assert(sizeof(Table)==7*8*52*14*4);
// Signed products in the dot products are bounded by Cauchy via the diagonal guard.
struct alignas(64) Gram{
 int32_t g[K][24][32];
 bool build(const Packed& F){
   for(int l=0;l<K;l++) {
      for(int i=0;i<N;i++){
        L d=0;
        for(int p=0;p<24;p++){int x=F.v[l][p][i];d+=L(x)*x;}
        if(d>Q)return false;
      }
      alignas(64) int32_t v[24][32]{};
      for(int p=0;p<24;p++)for(int i=0;i<N;i++)v[p][i]=F.v[l][p][i];
      for(int i=0;i<N;i++){
        auto a=_mm512_setzero_si512(),b=a;
        for(int p=0;p<24;p++){
            auto r=_mm512_set1_epi32(v[p][i]);
            a=_mm512_add_epi32(a,_mm512_mullo_epi32(r,_mm512_load_si512(v[p])));
            b=_mm512_add_epi32(b,_mm512_mullo_epi32(r,_mm512_load_si512(v[p]+16)));
        }
        _mm512_store_si512(g[l][i],a);_mm512_store_si512(g[l][i]+16,b);
      }
   }
   return true;
 }
 template<int B> Wide calc(const Graph& G,const Wire (&tab)[8][B]) const {
    Wide res=0;
    for(int i=0;i<N;i++)for(int l=0;l<K;l++)res-=Wide(g[l][i][i])*(1<<26);
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
        int slot=G.slot[i][j];
        L loss=0;
        __m512i h[K];
        for(int l=0;l<K;l++){
           int z=g[l][i][j];h[l]=_mm512_set1_epi32(z);loss+=min(z,0);
        }
        __m512i low=_mm512_set1_epi64(INT64_MAX);
        // Code 7 is the union of an added non-neighbour and a spoke.
        for(int group=(slot==7?6:slot);group<=slot;group++)
        for(int r=0;r<B;r++){
           auto& b=tab[group][r].b;
           __m512i y=_mm512_slli_epi64(_mm512_cvtepi32_epi64(_mm256_load_si256((__m256i*)b[0])),30);
           for(int l=0;l<K;l++){
              auto c=_mm512_cvtepi32_epi64(_mm256_load_si256((__m256i*)b[l+1]));
              y=_mm512_add_epi64(y,_mm512_mul_epi32(c,h[l]));
           }
           low=_mm512_min_epi64(low,y);
        }
        res+=Wide(_mm512_reduce_min_epi64(low))+loss;
    }
    return res;
 }
};
constexpr Wide DEN=Wide(1)<<56;
constexpr Wide cut=DEN*203930190663LL/1000000000;
inline bool pack(const Factors& F,Packed& t) {
 for(int l=0;l<K;l++)for(int p=0;p<24;p++)for(int j=0;j<N;j++){
    float a=F.x[l][p][j];
    if(!(fabsf(a)<.99f))return false;
    t.v[l][p][j]=int16_t(lrintf(32768*a));
 }
 return true;
}
inline Wide prove(const Packed& t,const Graph& G,const Table& T,int depth){
 Gram z;
 if(!z.build(t))return 0;
 if(depth==2)return z.calc(G,T.depth2);
 if(depth==4)return z.calc(G,T.depth4);
 assert(depth==5);return z.calc(G,T.depth5);
}
