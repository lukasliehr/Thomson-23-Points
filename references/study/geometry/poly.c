/* plantri 5.8 FILTER. Count non-4-connected survivors of the triangle condition.
   Invoke with -pc3m4f4 -e<3n-12>:<3n-6> -u N. No generation pruning. */
#include <assert.h>
#include <stdint.h>
#define FILTER audit_filter
#define SUMMARY audit_summary
static uint64_t allm, low, count[12][2];
static uint64_t by_degree[12][2][22];
#ifdef LINK_CENSUS
static uint64_t by_link[12][2][22][6][7][8];
#endif
static int audit_filter(int nbtot,int nbop,int doflip) {
  ++allm;
  for (int i=0;i<nv;++i) if(degree[i]>6)return FALSE;
  ++low;
  int k=3*nv-6-ne/2;
  assert(k>=0 && k<12 && nv<31);
  unsigned G[MAXN]={0};
  int tri=0;
  int mintri[7]={0,0,0,0,5,6,7};
  for(int i=0;i<nv;i++) {
    EDGE *e=firstedge[i],*f=e;
    int oldtri=tri;
    do{
      G[i]|=1u<<f->end;
      tri+=(f->left_facesize==3);
      f=f->next;
    }while(f!=e);
    if(tri-oldtri<mintri[degree[i]])mintri[degree[i]]=tri-oldtri;
  }
  int ct=0;
  for(int i=0;i<nv;++i)
    for(unsigned a=G[i]&~((2u<<i)-1);a;a&=a-1)
      ct+=__builtin_popcount(G[i]&G[__builtin_ctz(a)]);
  if(ct!=tri)return FALSE;
  int bad=0;
  /* 3-vertex cut iff deleting two and running connectivity after deleting a third fails.
     Only triples of cofacial vertices are needed for a polyhedron. */
  unsigned H[MAXN]={0};
  for(int i=0;i<nv;i++) {
    EDGE *e=firstedge[i],*f=e;
    H[i]=G[i];
    do{
      if(f->left_facesize==4) {
        EDGE *nxt=f->invers->next;
        /* Both possible turns are included to ensure overcoverage. */
        H[i]|=(1u<<nxt->end)|(1u<<f->invers->prev->end);
      }
      f=f->next;
    }while(f!=e);
  }
  const unsigned full=(1u<<nv)-1;
  for(int i=0;i<nv&&!bad;i++)
    for(unsigned a=H[i]&~((2u<<i)-1);a&&!bad;a&=a-1) {
      int j=__builtin_ctz(a);
      for(unsigned b=H[i]&H[j]&~((2u<<j)-1);b&&!bad;b&=b-1) {
        int l=__builtin_ctz(b);
        if((G[i]>>j&1)&&(G[i]>>l&1)&&(G[j]>>l&1))continue;
        unsigned allow=full&~((1u<<i)|(1u<<j)|(1u<<l));
        unsigned left=allow,pending=left&-left;
        while(pending) {
          int u=__builtin_ctz(pending);
          left&=~(1u<<u);
          pending=(pending|G[u])&left;
        }
        bad=!!left;
      }
    }
  ++count[k][bad];
  int n4=0;
  for(int i=0;i<nv;i++)n4+=degree[i]==4;
  ++by_degree[k][bad][n4];
#ifdef LINK_CENSUS
  ++by_link[k][bad][n4][mintri[4]][mintri[5]][mintri[6]];
  if(bad&&k<=5&&n4<=6&&n4<=4+k){
#else
  if(bad&&k<=2){
#endif
    printf("g6 %d %d ",k,n4); putchar(63+nv);
    int p=0,c=0;
    for(int j=1;j<nv;j++)for(int i=0;i<j;i++) {
      c=c*2+((G[j]>>i)&1);
      if(++p==6) {putchar(63+c); p=0;c=0;}
    }
    if(p)putchar(63+(c<<(6-p)));
    putchar(10);
  }
  return TRUE;
}
static void audit_summary(void) {
#ifdef LINK_CENSUS
  for(int k=0;k<12;k++)for(int n4=0;n4<=maxnv;n4++)
    for(int i=0;i<6;i++)for(int j=0;j<7;j++)for(int l=0;l<8;l++) {
      uint64_t a=by_link[k][0][n4][i][j][l], b=by_link[k][1][n4][i][j][l];
      if(a+b) printf("links %d %d %d %d %d %llu %llu\n",k,n4,i,j,l,(unsigned long long)a,(unsigned long long)b);
    }
#endif
  for(int k=0;k<12;k++)for(int n4=0;n4<=maxnv;n4++)
    if(by_degree[k][0][n4]+by_degree[k][1][n4])
      printf("degree %d %d %llu %llu\n",k,n4,(unsigned long long)by_degree[k][0][n4],(unsigned long long)by_degree[k][1][n4]);
  fprintf(stderr,"raw %llu low %llu\n",(unsigned long long)allm,(unsigned long long)low);
  for(int k=0;k<12;++k) if(count[k][0]+count[k][1])
    printf("%d %d %llu %llu\n",maxnv,k,(unsigned long long)count[k][0],(unsigned long long)count[k][1]);
}
