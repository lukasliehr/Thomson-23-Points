/* Plugin for plantri 5.8, use with -m4 (simple triangulations).
 * Variants -Dm4max=... -Dexmax=... control final degree filters.
 * Extensions four, five and S can reduce n4 by at most 1, 2 and 0,
 * and reduce sum_i max(deg(i)-6,0) by at most 0,1 and 0.
 * A degree above 7 can fall by at most 1 per vertex added. */
#ifndef m4max
#define m4max 23
#endif
#ifndef exmax
#define exmax 2
#endif
#ifndef maxval
#define maxval 7
#endif
#define FILTER tally
#define PRE_FILTER_MIN4 possible()
#define SUMMARY report
static long long counts[24][24][24][2];
static int possible(void){
    int f=0,s=0,rem=maxnv-nv;
    for (int i=0;i<nv;++i) {
        f+=degree[i]==4; s+=(degree[i]>6)*(degree[i]-6);
        if(degree[i]>maxval+rem)return 0;
    }
    return f<=m4max+2*rem && s<=exmax+rem;
}
static int tally(int nbtot,int nbop,int doflip){
    int f=0,s=0,m=0;
    for (int i=0;i<nv;++i) {
        f+=degree[i]==4; s+=(degree[i]>6)*(degree[i]-6);
        if(degree[i]>m)m=degree[i];
    }
    if(f>m4max || s>exmax || m>maxval)return 0;
    unsigned adj[24]={0};
    for(int i=0;i<nv;++i){
        EDGE *start=firstedge[i],*e=start;
        do{adj[i]|=1u<<e->end;e=e->next;}while(e!=start);
    }
    int sep=0;
    for(int i=0;i<nv && !sep;++i)
        for(unsigned v=adj[i]&((1u<<i)-1);v;v&=v-1)
            if(__builtin_popcount(adj[i]&adj[__builtin_ctz(v)])>2){sep=1;break;}
    counts[f][s][m][sep]++;
    return 1;
}
static void report(void){
    printf("n4,excess,maxval,no_sep_triangle,with_sep_triangle\n");
    for(int f=0;f<=maxnv;++f)
        for(int s=0;s<=maxnv;++s)
            for(int m=0;m<maxnv;++m)
                if(counts[f][s][m][0] || counts[f][s][m][1])
                    printf("%d,%d,%d,%lld,%lld\n",f,s,m,counts[f][s][m][0],counts[f][s][m][1]);
}
