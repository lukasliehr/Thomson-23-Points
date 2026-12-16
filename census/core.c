/* Plugin for plantri 5.8 with -m4c4. Counts admissible core degree sequences.
   The final graph has 23-nv more vertices, placed in distinct faces.
   Only necessary conditions are checked here, before choosing faces. */
#define FILTER census
#define PRE_FILTER_MIN4 possible()
#define SUMMARY statistics
static unsigned long long table[24][24][24];
static int possible(void){
    for(int i=0;i<nv;++i)if(degree[i]>8+maxnv-nv)return 0;
    return 1;
}
static int census(int a,int b,int c){
    int n4=0,n7=0,n8=0;
    for(int i=0;i<nv;++i){
        int d=degree[i];
        if(d>8)return 0;
        n4+=d==4; n7+=d==7; n8+=d==8;
    }
    ++table[n4][n7][n8];
    return 1;
}
static void statistics(void) {
    for(int a=0;a<24;a++)for(int b=0;b<24;b++)for(int c=0;c<24;c++)
        if(table[a][b][c])printf("%d %d %d %llu\n",a,b,c,table[a][b][c]);
}
