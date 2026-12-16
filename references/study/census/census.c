/* A plantri 5.8 plugin. Compile with -DMAXN=20 -DPLUGIN=../census.c,
   then run with -pc4 -u. No pruning. Edges are bidirected. */
#include <assert.h>
#define FILTER census_filter
#ifndef GRAPHFILE
#define SUMMARY census_summary
#endif
typedef unsigned long long ull_count;
static ull_count counts[MAXN][MAXN][MAXN+1][5][6][7][2];
static ull_count all_simple, over6;
static int census_filter(int nbtot,int nbop,int doflip) {
    ++all_simple;
    int n4=0;
    for(int i=0;i<nv;++i) {
        assert(degree[i]>=4);
        if(degree[i]>6) { ++over6; return FALSE; }
        n4+=(degree[i]==4);
    }
    int excess=3*nv-6-ne/2, tri=0, g[7]={0}, bad5=0;
    for(int i=0;i<nv;++i) {
        EDGE *start=firstedge[i],*e=start;
        int t=0,b=0;
        do {
            assert(e->left_facesize>=3);
            int k=e->left_facesize==3;
            t+=k;
            b|=k && (e->next->left_facesize==3);
            e=e->next;
        } while(e!=start);
        tri+=t;
        int d=degree[i];
        if(d==5 && t==2 && b) bad5=1;
        if(d-t>g[d]) g[d]=d-t;
    }
    assert(tri%3==0);
    int h=tri/3-ne+4*(nv-2);
    assert(0<=h && h<=excess && excess<MAXN);
    ++counts[excess][h][n4][g[4]][g[5]][g[6]][bad5];
    return TRUE;
}
static void census_summary(void) {
    fprintf(stderr,"raw %llu maximum_degree_gt_6 %llu\n",all_simple,over6);
    printf("n,deficit,H,n4,max_nont4,max_nont5,max_nont6,adjacent_2_at5,count\n");
    for(int k=0;k<MAXN;k++)
    for(int h=0;h<=k;h++)
    for(int a=0;a<=maxnv;a++)
    for(int i=0;i<=4;i++)
    for(int j=0;j<=5;j++)
    for(int l=0;l<=6;l++)
    for(int b=0;b<=1;b++) {
        ull_count q=counts[k][h][a][i][j][l][b];
        if(q) printf("%d,%d,%d,%d,%d,%d,%d,%d,%llu\n",maxnv,k,h,a,i,j,l,b,q);
    }
}
