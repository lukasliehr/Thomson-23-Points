#pragma once
#include <immintrin.h>
#include <cmath>
#include <cassert>
#include <algorithm>
#include <array>
#include <cstdint>
using namespace std;
// AVX-512 directed rounding in binary64. No library elementary functions in the proof.
#define BIN(name,intrin) inline double name(double a,double b){return _mm_cvtsd_f64(intrin(_mm_set_sd(a),_mm_set_sd(b),_MM_FROUND_TO_POS_INF|_MM_FROUND_NO_EXC));}
BIN(upadd,_mm_add_round_sd)
BIN(upmul,_mm_mul_round_sd)
BIN(updiv,_mm_div_round_sd)
inline double loadd(double a,double b){return -upadd(-a,-b);}
inline double lomul(double a,double b){return -upmul(-a,b);}
inline double lodiv(double a,double b){return -updiv(-a,b);}
inline double losqrt(double x){assert(x>=0);return _mm_cvtsd_f64(_mm_sqrt_round_sd(_mm_setzero_pd(),_mm_set_sd(x),_MM_FROUND_TO_NEG_INF|_MM_FROUND_NO_EXC));}
inline double upsqrt(double x){assert(x>=0);return _mm_cvtsd_f64(_mm_sqrt_round_sd(_mm_setzero_pd(),_mm_set_sd(x),_MM_FROUND_TO_POS_INF|_MM_FROUND_NO_EXC));}
struct R {
 double l,h;
 R():l(0),h(0){}
 R(double a):l(a),h(a){}
 R(double a,double b):l(a),h(b){}
 double mid()const{return .5*(l+h);}
 double mag()const{return max(abs(l),abs(h));}
 R operator-() const {return {-h,-l};}
 R& operator+=(R b){l=loadd(l,b.l);h=upadd(h,b.h);return *this;}
 R& operator-=(R b){l=loadd(l,-b.h);h=upadd(h,-b.l);return *this;}
};
inline R operator+(R a,R b){return {loadd(a.l,b.l),upadd(a.h,b.h)};}
inline R operator-(R a,R b){return {loadd(a.l,-b.h),upadd(a.h,-b.l)};}
inline R operator*(R a,R b){
 if(a.l>=0){
    if(b.l>=0)return {lomul(a.l,b.l),upmul(a.h,b.h)};
    if(b.h<=0)return {lomul(a.h,b.l),upmul(a.l,b.h)};
    return {lomul(a.h,b.l),upmul(a.h,b.h)};
 }
 if(a.h<=0){
    if(b.l>=0)return {lomul(a.l,b.h),upmul(a.h,b.l)};
    if(b.h<=0)return {lomul(a.h,b.h),upmul(a.l,b.l)};
    return {lomul(a.l,b.h),upmul(a.l,b.l)};
 }
 if(b.l>=0)return {lomul(a.l,b.h),upmul(a.h,b.h)};
 if(b.h<=0)return {lomul(a.h,b.l),upmul(a.l,b.l)};
 return {min(lomul(a.l,b.h),lomul(a.h,b.l)),max(upmul(a.l,b.l),upmul(a.h,b.h))};
}
inline R inv(R a){assert(a.l>0);return {lodiv(1,a.h),updiv(1,a.l)};}
inline R operator/(R a,R b){return a*inv(b);}
inline R sq(R a){return {a.l>=0?lomul(a.l,a.l):a.h<=0?lomul(a.h,a.h):0,upmul(a.mag(),a.mag())};}
inline R root(R a){return {losqrt(a.l),upsqrt(a.h)};}
inline R pos(R a){return {max(0.,a.l),max(0.,a.h)};}
inline R rat(int a,int b){return {lodiv(a,b),updiv(a,b)};}
inline R atanR(R x){
 // Two half-angle reductions. A residual bound follows from the alternating series.
 for(int i=0;i<2;i++)x=x/(1+root(1+sq(x)));
 assert(x.mag()<=.42);
 static const auto coef=[](){array<R,20> u;for(int i=0;i<20;i++)u[i]=rat(1,2*i+1);return u;}();
 R y=sq(x),w=coef[19];
 for(int i=18;i>=0;i--)w=coef[i]-y*w;
 // 4*(.42)^41/41 < 2^-53
 return 4*x*w+R(-0x1p-52,0x1p-52);
}
inline const R PI=4*atanR(R(1.));
inline void sanity(){
 assert((_mm_getcsr()&0x8040)==0);
 assert(upadd(1,0x1p-60)>1 && loadd(1,0x1p-60)==1);
 assert(updiv(1,10)>lodiv(1,10)&&upsqrt(2)>losqrt(2));
 assert(PI.l>3.14159265358&&PI.h<3.14159265360);
}
