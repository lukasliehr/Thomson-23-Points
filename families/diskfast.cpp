// Discovery only. A 21-face connected subset using all nodes gives a disk.
#include <bit>
#include <array>
#include <iostream>
#include <algorithm>
#include <utility>
using namespace std;
using U=unsigned long long;
int z[44][3]; U N[44],V[44];
int best=100,dist=1000;U win=0; long long cnt=0;
int main(){
 int n;
 while(cin>>n){
    win=0;best=100;dist=1000;cnt=0;
    for(int i=0;i<n;i++){
      V[i]=0;N[i]=0;
      for(int&x:z[i]){cin>>x;V[i]|=1ull<<x;}
      for(int j=0;j<i;j++)if(popcount(V[j]&V[i])==2){N[i]|=1ull<<j;N[j]|=1ull<<i;}
    }
    auto expand=[&](auto &self,int j,int rem,U skip)->void {
      if(rem){
        for(int i=j;i<=n-rem;i++)self(self,i+1,rem-1,skip|(1ull<<i));
        return;
      }
      U w=((1ull<<n)-1)&~skip,p=w&-w,seen=0,K=0;
      while(p){
        int i=countr_zero(p);K|=V[i];seen|=1ull<<i;p=(p|N[i])&w&~seen;
      }
      if(w!=seen||popcount(K)!=23)return;
      ++cnt;
      for(U h=w;h;h&=h-1){
        U f=h&-h,used=f;int d=0,total=0;
        while(used!=w){
           d++;U a=0;
           for(U t=f;t;t&=t-1)a|=N[countr_zero(t)];
           f=a&w&~used;total+=d*popcount(f);used|=f;
        }
        if(make_pair(d,total)<make_pair(best,dist))best=d,dist=total,win=w;
      }
    };
    expand(expand,0,n-21,0);
    cout<<cnt<<" "<<best<<" "<<dist<<" "<<win<<endl;
 }
}
