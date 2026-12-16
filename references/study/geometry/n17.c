/* plantri 5.8 FILTER for all N17 graph candidates. Apply -pc3m4f5 -e39:45. */
#include <assert.h>
#include <stdint.h>
#define FILTER audit17_filter
#define SUMMARY audit17_summary
static uint64_t allm, count17[7][2][19];
static int audit17_filter(int nbtot,int nbop,int doflip) {
  ++allm;
  int r=0;
  for (int i=0;i<nv;++i) {
    if(degree[i]>6)return FALSE;
    r+=degree[i]==4;
  }
  int k=3*nv-6-ne/2;
  assert(k>=0 && k<=6 && nv==17);
  unsigned G[MAXN]={0};
  int tri=0, pent=0;
  for(int i=0;i<nv;i++) {
    EDGE *e=firstedge[i],*f=e;
    do{
      G[i]|=1u<<f->end;
      tri+=(f->left_facesize==3);
      pent+=(f->left_facesize==5);
      if(pent>5)return FALSE;
      f=f->next;
    }while(f!=e);
  }
  int ct=0;
  for(int i=0;i<nv;++i)
    for(unsigned a=G[i]&~((2u<<i)-1);a;a&=a-1)
      ct+=__builtin_popcount(G[i]&G[__builtin_ctz(a)]);
  if(ct!=tri)return FALSE;
  assert(pent%5==0);
  ++count17[k][pent/5][r];
  return TRUE;
}
static void audit17_summary(void) {
  fprintf(stderr,"raw %llu\n",(unsigned long long)allm);
  for(int k=0;k<=6;k++)for(int h=0;h<=1;h++)for(int r=0;r<=17;r++)
    if(count17[k][h][r])
      printf("%d %d %d %llu\n",k,h,r,(unsigned long long)count17[k][h][r]);
}
