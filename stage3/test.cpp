#include "box.hpp"
#include <iostream>
using namespace std;
int main(){
 assert(fegetround()==FE_TONEAREST);
 long n=0;
 for(int k=-10000;k<=10000;k++)for(int l=0;l<=2;l++){
  double x=ldexp(k/10000.,l==0?-5:l==1?0:4);
  B y=atanB(x);
  assert(finite(y)&&y.a<=atanl(x)&&y.b>=atanl(x));
  ++n;
 }
 cout<<"atan encloses long-double values at "<<n<<" test points"<<endl;
}
