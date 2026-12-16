/* Graph6 cross-check of the generated histogram header. */
#include <stdio.h>
#include <assert.h>
#include "hist18.h"
int main(void) {
    char row[100];
    long long total=0,left=0;
    while (fgets(row,sizeof row,stdin)) {
        assert(row[0]=='Q');
        unsigned adj[18]={0};
        int m=0,v=0,q=0;
        for(int i=1;i<18;i++)for(int j=0;j<i;j++,q++) {
            if(((row[1+q/6]-63)>>(5-q%6))&1) {
                adj[i]|=1u<<j;
                adj[j]|=1u<<i;
                m++;
            }
        }
        for(int i=0;i<18;i++) {
            int d=__builtin_popcount(adj[i]);
            assert(d>=4 && d<=6);
            v+=d==4;
        }
        if(v>6 || v+m>52)continue;
        total++;
        if(!hist18_excluded(adj))left++;
    }
    printf("%lld %lld\n",total,left);
}
