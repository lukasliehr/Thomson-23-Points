/* Direct combined count using -pc3m4 -f4 -e43:48. No separator test.
   Apply the same degree caps as the -pc4 run. The Euler face count is
   2m-4(n-2) triangular faces. Enforce that many 3-cycles exactly. */
#include "capped.c"
#undef FILTER
#define FILTER allpoly_filter
static int allpoly_filter(int nbtot,int nbop,int doflip) {
    if(!cap_filter(nbtot,nbop,doflip))return FALSE;
    unsigned adj[18]={0};
    for(int i=0;i<18;i++) {
        EDGE *start=firstedge[i],*e=start;
        do {
            adj[i]|=1u<<e->end;
            e=e->next;
        } while(e!=start);
    }
    int t=0;
    for(int i=0;i<18;i++)
        for(unsigned b=adj[i]&((1u<<i)-1);b;b&=b-1) {
            unsigned j=__builtin_ctz(b);
            t+=__builtin_popcount(adj[j]&adj[i]&((1u<<j)-1));
        }
    assert(t>=ne-64);
    return t==ne-64;
}
