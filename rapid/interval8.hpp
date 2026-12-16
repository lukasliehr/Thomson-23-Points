#pragma once
#include <immintrin.h>
#include <cassert>
#include <cmath>
#include <algorithm>
#include <cstdint>
// All arithmetic used to assert bounds on a box is directed outward.
// Each lane contains an independent interval.
namespace Eight {
using Z=__m512d;
using Mask=__mmask8;
constexpr int DN=_MM_FROUND_TO_NEG_INF|_MM_FROUND_NO_EXC;
constexpr int UP=_MM_FROUND_TO_POS_INF|_MM_FROUND_NO_EXC;
inline Z z(double x){return _mm512_set1_pd(x);}
inline Z low(Z x,Z y){return _mm512_min_pd(x,y);}
inline Z high(Z x,Z y){return _mm512_max_pd(x,y);}
inline Z pos(Z x){return high(x,z(0));}
inline Z clamp1(Z x){return low(z(1),pos(x));}
inline Mask gt(Z x,Z y){return _mm512_cmp_pd_mask(x,y,_CMP_GT_OQ);}
inline Z sel(Mask k,Z a,Z b){return _mm512_mask_blend_pd(k,b,a);}
inline Z dnadd(Z x,Z y){return _mm512_add_round_pd(x,y,DN);}
inline Z upadd(Z x,Z y){return _mm512_add_round_pd(x,y,UP);}
inline Z dnsub(Z x,Z y){return _mm512_sub_round_pd(x,y,DN);}
inline Z upsub(Z x,Z y){return _mm512_sub_round_pd(x,y,UP);}
inline Z dnmul(Z x,Z y){return _mm512_mul_round_pd(x,y,DN);}
inline Z upmul(Z x,Z y){return _mm512_mul_round_pd(x,y,UP);}
inline Z dndiv(Z x,Z y){return _mm512_div_round_pd(x,y,DN);}
inline Z updiv(Z x,Z y){return _mm512_div_round_pd(x,y,UP);}
inline Z neg(Z a){return -a;}
struct V {
 Z a,b;
 V():a(z(0)),b(z(0)){}
 V(double t):a(z(t)),b(z(t)){}
 V(B t):a(z(t.a)),b(z(t.b)){}
 V(Z t):a(t),b(t){}
 V(Z l,Z h):a(l),b(h){}
 inline Z mag()const{return high(-a,b);}
 inline Z abmin()const{return pos(high(a,-b));}
 inline Z sum()const{return a+b;}
};
inline V operator-(V x){return {-x.b,-x.a};}
inline V operator+(V x,V y){return {dnadd(x.a,y.a),upadd(x.b,y.b)};}
inline V operator-(V x,V y){return {dnsub(x.a,y.b),upsub(x.b,y.a)};}
inline V operator*(V x,V y){
 return {low(low(dnmul(x.a,y.a),dnmul(x.a,y.b)),low(dnmul(x.b,y.a),dnmul(x.b,y.b))),
         high(high(upmul(x.a,y.a),upmul(x.a,y.b)),high(upmul(x.b,y.a),upmul(x.b,y.b)))};
}
inline V operator*(V x,double t){return t<0?V(dnmul(x.b,z(t)),upmul(x.a,z(t))):V(dnmul(x.a,z(t)),upmul(x.b,z(t)));}
inline V operator*(double t,V x){return x*t;}
inline V positive_mult(V x,V y){
 return {dnmul(x.a,y.a),upmul(x.b,y.b)};
}
inline V leftpos(V x,V y){
 return {dnmul(sel(gt(y.a,z(0)),x.a,x.b),y.a),upmul(sel(gt(y.b,z(0)),x.b,x.a),y.b)};
}
inline V inverse(V x){return {dndiv(z(1),x.b),updiv(z(1),x.a)};}
inline V operator/(V x,V y){return leftpos(inverse(y),x);}
inline V squared(V x){auto s=x.abmin(),m=x.mag();return {dnmul(s,s),upmul(m,m)};}
inline V root8(V x){return {_mm512_sqrt_round_pd(x.a,DN),_mm512_sqrt_round_pd(x.b,UP)};}
inline V absolute(V x){return {x.abmin(),x.mag()};}
inline V at8(V x){
 for(int i=0;i<3;i++)x=x/(1+root8(1+squared(x)));
 assert(gt(z(.2),x.mag())==255);
 V y=squared(x),r=V(pad(-1./23));
 for(int i=10;i>=0;i--)r=V(pad((i%2?-1.:1.)/(2*i+1)))+leftpos(y,r);
 return 8*(x*r+V(B(-2.e-19,2.e-19)));
}
inline V clip(V x){return {clamp1(x.a),clamp1(x.b)};}
inline V ramp(V x){static const B k=B(69)/100,d=B(25)/6;return clip((V(k)-x)*V(d));}
inline V smooth(V x){return clip(squared(x)*(3-2*x));}
inline bool finite8(V x){return gt(z(1.e60),x.mag())==255 && gt(x.a,x.b)==0;}
}
