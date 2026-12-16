/* The universal degree certificate allows degree eight counts 0,1,2,3
   with respective b caps 14,13,11,6. */
#ifndef BMAX
#define BMAX 14
#endif
#ifndef BMIN
#define BMIN 11
#endif
#define FILTER keep
#define PRE_FILTER_MIN4 possible()
static int possible(void){
   int rem=maxnv-nv;
   for(int i=0;i<nv;i++)if(degree[i]>8+rem)return 0;
   return 1;
}
static int keep(int x,int y,int z){
   static const int cap[4]={14,13,11,6};
   int r=0,k=0;
   for(int i=0;i<nv;i++){
      if(degree[i]>8)return 0;
      r+=(degree[i]==4)+(degree[i]>6)*(degree[i]-6);
      k+=degree[i]==8;
   }
   return k<=3 && r<=cap[k] && r>=BMIN && r<=BMAX;
}
