/* Select a prescribed band of the completed 4-connected core census.
   Defect of a vertex is max(0,5-d,d-6). */
#ifndef BMAX
#define BMAX 4
#endif
#ifndef BMIN
#define BMIN 0
#endif
#define FILTER keep
#define PRE_FILTER_MIN4 possible()
static int possible(void){
   int r=0,rem=maxnv-nv;
   for(int i=0;i<nv;i++){
      if(degree[i]>8+rem)return 0;
      r+=(degree[i]==4)+(degree[i]>6)*(degree[i]-6);
   }
   return r<=BMAX+3*rem;
}
static int keep(int x,int y,int z){
   int r=0;
   for(int i=0;i<nv;i++){
      if(degree[i]>8)return 0;
      r+=(degree[i]==4)+(degree[i]>6)*(degree[i]-6);
   }
   return r>=BMIN && r<=BMAX;
}
