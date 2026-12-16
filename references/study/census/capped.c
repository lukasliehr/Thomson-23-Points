/* Compile as a plantri 5.8 plugin. H=0 d<=5, degrees 4..6 and n4<=min(6,4+d).
   During the polytope phase, edge deletion under minimum degree four
   can only increase n4. A vertex already over degree 6 needs at least
   that many excess incident edges removed. */
#include <assert.h>
#define FILTER cap_filter
#define PRE_FILTER_POLY cap_future()
static int cap_future(void) {
    int a=0,steps=ne/2-43;
    for(int i=0;i<nv;++i) {
        if(degree[i]==4)++a;
        if(a>6 || degree[i]>6+steps)return FALSE;
    }
    return TRUE;
}
static int cap_filter(int nbtot,int nbop,int doflip) {
    int a=0,d=48-ne/2;
    assert(nv==18 && d>=0 && d<=5);
    for(int i=0;i<nv;++i) {
        if(degree[i]>6)return FALSE;
        a+=degree[i]==4;
    }
    return a<=6 && a<=4+d;
}
