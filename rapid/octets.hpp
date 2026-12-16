#include "interval8.hpp"
namespace Eight {
struct Box3{
 Keys ix;
 int dep;
 array<double,3> c,r;
};
struct Unis{
 V val,slope,H,Hm,Hp,G,Gm,Gp;
};
struct Gather{
 alignas(64) double c[8],r[8];
 alignas(64) double a[8][8],b[8][8];
 void put(int j,const Shape& s){
    c[j]=s.c;r[j]=s.h;
    const B v[8]={s.atmid,s.der,s.H,s.hm,s.hp,s.G,s.gm,s.gp};
    for(int k=0;k<8;k++){a[k][j]=v[k].a;b[k][j]=v[k].b;}
 }
 V v(int i)const{return {_mm512_load_pd(a[i]),_mm512_load_pd(b[i])};}
 Unis get()const{return {v(0),v(1),v(2),v(3),v(4),v(5),v(6),v(7)};}
};
struct Octets:public Face{
 using Face::lam;
 static void transfer(const Opp& w,int i,V *m,V *t,V *dc,V D0,V D,V di2,V& val,V *grad){
    if(!w.active())return;
    int j=(i+1)%3,k=(i+2)%3;
    V a(w.a),b(w.b),c(w.z);
    const static B q=B(3)/5;
    V w0=smooth(ramp(m[i]));
    val=val+w0*(a*((m[j]+m[k])/root8(2+2*m[i])-.75)-c*.5)
           +(1-w0)*b*(D0/root8(1-squared(m[i]))-V(q));
    V y=ramp(t[i]),v=smooth(y),dv=-25*y*(1-y);
    V pinv=inverse(root8(2+2*t[i])),p=(t[j]+t[k])*pinv,h=D/root8(1-squared(t[i]));
    grad[i]=grad[i]+dv*(a*(p-.75)-c*.5-b*(h-V(q)))-v*a*p/(2+2*t[i]);
    grad[j]=grad[j]+v*a*pinv;grad[k]=grad[k]+v*a*pinv;
    V r0=(1-v)*b*h;
    for(int k=0;k<3;k++)grad[k]=grad[k]+r0*dc[k]*di2;
    grad[i]=grad[i]+r0*t[i]/(1-squared(t[i]));
 }
 bool check(double target,double delta){
    assert((_mm_getcsr()&0x8040)==0);
    vector<Box3> jobs;jobs.reserve(1024);
    Box3 init;init.dep=0;
    for(int i=0;i<3;i++){
       init.ix[i]=1;init.c[i]=z[i].save[1].c;init.r[i]=z[i].save[1].h;
    }
    jobs.push_back(init);
    minok=1.e9;cnt=0;goal=target;tol=delta;
    while(!jobs.empty()){
       int n=std::min(8,int(jobs.size()));cnt+=n;
       if(cnt>limit)return false;
       Box3 row[8];for(int j=0;j<n;j++){row[j]=jobs.back();jobs.pop_back();}
       for(int j=n;j<8;j++)row[j]=row[0];
       if(!block(row,n,jobs))return false;
    }
    return true;
 }
 bool block(const Box3* row,int n,vector<Box3>&jobs){
    V t[3],m[3],u[3],dc[3],dg[3],a[3],d0[3],del[3];
    Z r[3];
    static const B kk=B(6561)/10000;
    V height(kk),den=1-height;
    for(int i=0;i<3;i++){
       alignas(64) double C[8],R[8];
       for(int b=0;b<8;b++){C[b]=row[b].c[i];R[b]=row[b].r[i];}
       Z v=_mm512_load_pd(C);r[i]=_mm512_load_pd(R);m[i]=v;
       t[i]=V(v-r[i],v+r[i]);u[i]=t[i]-height;del[i]=m[i]-height;
    }
    V base=1+2*m[0]*m[1]*m[2]-squared(m[0])-squared(m[1])-squared(m[2]);
    V g=den*(squared(den)-squared(del[0])-squared(del[1])-squared(del[2]))+2*del[0]*del[1]*del[2];
    Z dr=Eight::z(0),gr=dr;
    for(int i=0;i<3;i++){
       int j=(i+1)%3,k=(i+2)%3;
       dc[i]=positive_mult(t[j],t[k])-t[i];d0[i]=positive_mult(m[j],m[k])-m[i];
       dg[i]=2*(u[j]*u[k]-leftpos(den,u[i]));
       gr=upadd(gr,upmul(r[i],dg[i].mag()));
       dr=upadd(dr,upmul(r[i],upadd(upmul(Eight::z(2.),d0[i].mag()),r[i])));
       dr=upadd(dr,upmul(upmul(Eight::z(2.),m[i].a),upmul(r[j],r[k])));
    }
    dr=upadd(dr,upmul(Eight::z(2.),upmul(r[0],upmul(r[1],r[2]))));
    Mask outside=gt(Eight::z(0),upadd(g.b,gr));
    if(outside==255)return true;
    V D2=base+V(-dr,dr);
    Mask usable=gt(D2.a,Eight::z(.001));
    Z best=Eight::z(-1.e30),axis=Eight::z(0),score=axis;
    V val=0;
    if(usable){
       D2=V(sel(usable,D2.a,Eight::z(1)),sel(usable,D2.b,Eight::z(1)));
       base=V(sel(usable,base.a,Eight::z(1)),sel(usable,base.b,Eight::z(1)));
       V D0=root8(base),di0=inverse(D0),D=root8(D2),di=inverse(D),di2=inverse(D2);
       V hs=0,J=0,der[3]; Unis P[3];
       for(int i=0;i<3;i++){
          Gather gather;
          for(int b=0;b<8;b++){
            const Box3& p=row[b]; int key=p.ix[i];
            if(key<512)gather.put(b,z[i].save[key]);
            else gather.put(b,z[i].get(key,p.c[i],p.r[i]));
          }
          P[i]=gather.get();auto& h=P[i];
          int j=(i+1)%3,k=(i+2)%3;
          a[i]=1+t[i]-t[j]-t[k];V b=1+m[i]-m[j]-m[k];
          V j0=leftpos(di0,b),ji=leftpos(di,a[i]);
          V w0=inverse(1+10*absolute(j0)),w=inverse(1+10*absolute(ji));
          h.H=h.H+leftpos(squared(w),h.G);
          h.Hp=h.Hp+leftpos(w,h.Gp);
          hs=hs+h.H;J=J+h.H*a[i];
          val=val+h.val-(h.Hm+leftpos(w0,h.Gm))*j0;
       }
       V omega=2*at8(D0/(1+m[0]+m[1]+m[2]));
       val=val+lam[0]*(omega-V(4*pi/42));
       for(int i=1;i<3;i++)if(lam[i]!=lam[0]){
          V alpha=V(pi*.5)-at8(-leftpos(di0,d0[i]));
          val=val+(lam[i]-lam[0])*(alpha-V(23*pi/63));
       }
       for(int i=0;i<3;i++){
          int j=(i+1)%3,k=(i+2)%3;
          V v=-lam[i]*a[i]/(1+t[i])-((lam[j]-lam[i])*dc[k]+(lam[k]-lam[i])*dc[j])/(1-squared(t[i]));
          der[i]=P[i].slope+leftpos(di,v+hs-2*P[i].H-P[i].Hp*a[i]+J*dc[i]*di2);
       }
       for(int i=0;i<3;i++)transfer(corr[i],i,m,t,dc,D0,D,di2,val,der);
       if(!finite8(val)||!finite8(der[0])||!finite8(der[1])||!finite8(der[2]))return false;
       auto trial=[&](Z nu){
          V X=val-V(nu)*g; Z loss=Eight::z(0),q=loss,local=loss;
          for(int i=0;i<3;i++){
             V t=der[i]-V(nu)*dg[i];
             Z h=upmul(r[i],t.mag());
             loss=upadd(loss,h);
             Z priority=h-Eight::z(.6)*r[i]*t.abmin();
             q=sel(gt(priority,local),Eight::z(i),q);local=high(priority,local);
          }
          Z val=dnsub(X.a,loss);axis=sel(gt(val,best),q,axis);best=high(val,best);
       };
       trial(Eight::z(0));
       Mask active=usable&~outside&~gt(best,Eight::z(goal))&gt(gr,g.a);
       if(active){
          for(int j=0;j<3;j++){
             Z z=dg[j].sum();
             Z u=der[j].sum()/sel(gt(_mm512_abs_pd(z),Eight::z(1.e-12)),z,Eight::z(1));
             u=sel(gt(u,Eight::z(0))&gt(Eight::z(10),u),u,Eight::z(0));
             trial(u);
          }
       }
    }
    for(int i=0;i<n;i++){
       if((outside>>i)&1)continue;
       auto p=row[i];int wide=int(std::max_element(p.r.begin(),p.r.end())-p.r.begin());
       if((usable>>i)&1){
          if(best[i]>goal){minok=std::min(minok,best[i]);continue;}
          if((g.a[i]>=0&&val.b[i]-best[i]<tol)||p.r[wide]<.05*tol){
             goal=best[i]-.15*tol;minok=std::min(minok,best[i]);continue;
          }
       }
       int k=((usable>>i)&1)?int(axis[i]):wide;
       if(p.r[k]*16<p.r[wide])k=wide;
       if(p.ix[k]>(1<<28)||p.dep>=72)return false;
       p.ix[k]*=2;p.dep++;p.r[k]*=.5;
       double old=p.c[k];p.c[k]=old+p.r[k];auto h=p;
       p.c[k]=old-p.r[k];h.ix[k]++;jobs.push_back(h);jobs.push_back(p);
    }
    return true;
 }
};
}
