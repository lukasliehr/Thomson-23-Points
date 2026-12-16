/* Compile as a plantri 5.8 plugin. During the edge deletion phase each
   vertex of degree four keeps all its neighbours. Thus an edge joining
   two degree-four vertices persists into every descendant. */
#include "census.c"
#undef FILTER
#define FILTER no44_filter
#define PRE_FILTER_POLY no44_ok()
static int no44_ok(void) {
    for(int i=0;i<nv;++i)if(degree[i]==4) {
        EDGE *start=firstedge[i],*e=start;
        do {
            if(degree[e->end]==4)return FALSE;
            e=e->next;
        } while(e!=start);
    }
    return TRUE;
}
static int no44_filter(int nbtot,int nbop,int doflip) {
    return no44_ok() && census_filter(nbtot,nbop,doflip);
}
