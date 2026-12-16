/* A plantri plugin for -pc3m4 -f4 -g. Keep exactly graphs with maximum
   degree six, no nonfacial triangles, and a separating triple. */
#include <assert.h>
#include <stdint.h>
#define FILTER extra_filter
static int extra_filter(int nbtot,int nbop,int doflip) {
    unsigned adj[MAXN]={0};
    for(int i=0;i<nv;++i) {
        if(degree[i]>6)return FALSE;
        EDGE *start=firstedge[i],*e=start;
        do {
            adj[i]|=1u<<e->end;
            e=e->next;
        } while(e!=start);
    }
    int t=0;
    for(int i=0;i<nv;i++)
        for(int j=0;j<i;j++)
            if((adj[i]>>j)&1)t+=__builtin_popcount(adj[i]&adj[j]);
    int d=3*nv-6-ne/2;
    assert(0<=d && d<=2 && t>=3*(2*nv-4-2*d));
    if(t!=3*(2*nv-4-2*d) || d==0) return FALSE;
    for(int i=2;i<nv;i++)for(int j=1;j<i;j++)for(int k=0;k<j;k++) {
        unsigned rem=((1u<<nv)-1) ^ (1u<<i) ^ (1u<<j) ^ (1u<<k),front=rem & -rem;
        while(front) {
            unsigned next=0;
            rem^=front;
            while(front) {
                next|=adj[__builtin_ctz(front)];
                front&=front-1;
            }
            front=next&rem;
        }
        if(rem)return TRUE;
    }
    return FALSE;
}
