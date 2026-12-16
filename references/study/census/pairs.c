/* A plantri 5.8 plugin. H=0. Record degree-four neighbour statistics.
   Compile with -DMAXN=20 -DPLUGIN=../pairs.c, use -pc4 -f4 -u -e(3n-12):.
*/
#include <assert.h>
#include <stdint.h>
#define FILTER pair_filter
#define SUMMARY pair_summary
static uint64_t pair_counts[7][21][8][3][3][8];
static int pair_filter(int nbtot,int nbop,int doflip) {
    unsigned fours=0;
    for(int i=0;i<nv;++i) {
        if(degree[i]>6) return FALSE;
        if(degree[i]==4)fours|=1u<<i;
    }
    int d=3*nv-6-ne/2;
    assert(0<=d && d<=6 && nv<=20);
    int types=0,has45=0,has46=0,flags=0;
    for(int i=0;i<nv;i++) {
        EDGE *start=firstedge[i],*e=start;
        int n4=0,t=0,b=0;
        do {
            assert(e->left_facesize==3 || e->left_facesize==4);
            int k=e->left_facesize==3;
            t+=k;
            b|=k && (e->next->left_facesize==3);
            if(fours&(1u<<e->end)) {
                n4++;
                if(degree[i]==4) {
                    int c=k+(e->invers->left_facesize==3);
                    types|=1<<c;
                }
            }
            e=e->next;
        } while(e!=start);
        int h=degree[i];
        if(h==5 && n4>has45)has45=MIN(2,n4);
        if(h==6 && n4>has46)has46=MIN(2,n4);
        if(h-t>(h==6?2:3) || (h==5 && t==2 && b))flags|=1;
        if(h-t>(h==6?1:2))flags|=2;
        if(h-t>1)flags|=4;
    }
    ++pair_counts[d][__builtin_popcount(fours)][types][has45][has46][flags];
    return TRUE;
}
static void pair_summary(void) {
    puts("n,d,n4,edge44_mask,max4at5,max4at6,failed_profiles,count");
    for(int i=0;i<=6;i++)
    for(int j=0;j<=maxnv;j++)
    for(int k=0;k<8;k++)
    for(int s=0;s<3;s++)
    for(int t=0;t<3;t++)
    for(int v=0;v<8;v++) {
        uint64_t c=pair_counts[i][j][k][s][t][v];
        if(c) printf("%d,%d,%d,%d,%d,%d,%d,%llu\n",maxnv,i,j,k,s,t,v,(unsigned long long)c);
    }
}
