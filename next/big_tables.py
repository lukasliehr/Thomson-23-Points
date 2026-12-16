from build_tables import *
peak=[11952782772,-71297501024,-25660208662,-13558110818,-5165439614,-605689856,-1595398710]
def domains(cap0=193,cap1=498):
    t=Q(3122,10000)
    out=[(Q(-1),Q(cap0,1000),0)]
    out+=[(2*m*t*t/(1+(m-1)*Q(808,1000))-1,Q(cap1 if m==1 else 530,1000),0) for m in range(1,5)]
    out+=[(t,Q('.808'),1),(Q(-1),Q(cap1,1000),0),(Q('.680'),Q('.808'),2),(Q('.358'),Q('.516'),1),
          (Q('-.49'),Q(cap1,1000),0),(Q('-.49'),Q('.517'),0)]
    assert Q('.3122')*Q('.68')+Q('.49')>0 and (Q('.3122')*Q('.68')+Q('.49'))**2>(1-Q('.3122')**2)*(1-Q('.68')**2)
    return out
def make(cname,coeff,weight=100,slope=0,depth=5,caps=(193,498)):
    import numpy as np
    P=poly(coeff,weight)
    dom=domains(*caps)
    with open(cname+'.gt','wb') as f:
        for i,(l,r,flag) in enumerate(dom):
            G=P if flag else polynomials(6)
            if flag==2:
                G=[G[0].copy()]+G[1:]
                G[0][1]+=Q(slope,1000)*(Q('.766')-1)
                G[0][3]+=Q(slope,2000)
            seq=np.array(pieces(l,r,G,depth),dtype='<i4')
            f.write(seq.reshape(-1,8,7).transpose(0,2,1).copy().tobytes())
        for bins in [24,40,64,96]:
            for i,(l,r,flag) in enumerate(dom):
                s=np.linspace(float(l),float(r),bins)
                v=(2-2*s)**(-.5)
                if flag:v+=np.polynomial.chebyshev.chebval((s-.56)/.26,np.array(coeff)*weight/1.e14)
                if flag==2:v+=slope*.001*(.766-s)
                T=np.c_[-v,2*np.polynomial.legendre.legvander(s,6)[:,1:]].astype('<f4')
                f.write(T.tobytes())
if __name__=='__main__':
    make('sharp',peak)
    make('charge',peak,slope=180)
    make('anew',new)
