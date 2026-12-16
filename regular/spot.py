"""Diagnostic derivative cross-check. It cannot certify any graph."""
from verify import *
import subprocess, tempfile
import mpmath as mp
mp.mp.dps=55
def run():
    code=Path('verify.cpp').read_text()
    code=code.replace('using T=array<R,3>;', 'using T=array<R,3>; static double *src,*out; static int faceid; extern "C" void spot(double *a,double *b){src=a;out=b;}')
    code=code.replace('      double lower=value.l;', '''      double* u=out+8*faceid;
      u[0]=value.l;u[1]=value.h;
      for(int i=0;i<3;i++){u[2+i*2]=grad[i].l;u[3+i*2]=grad[i].h;}
      return;
      double lower=value.l;''')
    code=code.replace('   w.visit(domain,','   faceid=z;for(int i=0;i<3;i++)domain[i]=src[3*z+i];w.visit(domain,')
    with tempfile.TemporaryDirectory(dir='.') as tmp:
        path=Path(tmp)/'diagnostic.cpp';libpath=Path(tmp)/'diagnostic.so'
        path.write_text(code)
        subprocess.run(['g++','-O3','-march=native','-ffp-contract=off','-fno-fast-math','-frounding-math','-fPIC','-shared','-std=c++20','-I.',str(path),'-o',str(libpath)],check=True)
        lib=ct.CDLL(str(libpath.resolve()));sp=lib.spot;sp.argtypes=[ct.c_void_p]*2;sp.restype=None
        f=lib.prove;f.argtypes=[ct.c_void_p]*6+[ct.c_longlong,ct.c_int,ct.c_int,ct.c_void_p,ct.c_int];f.restype=ct.c_double
        rng=np.random.default_rng(8642)
        for idx in (145,147,972):
            C=Mesh(idx);id0,W,floor=load(f'certs/{idx}.xz')
            assert idx==id0
            opp=np.full(190,-1,dtype='i');opp[np.searchsorted(C.R,C.opp)]=np.arange(63)
            x=rng.uniform(size=(3,42));h=.58+x[0]*.45
            u=h+(np.pi-3*h)*x[1];v=h+(np.pi-3*h)*(1-x[1])*x[2]
            t=np.ascontiguousarray(1-.192*(np.sin(np.stack([u,v,np.pi-u-v],axis=1))/np.sin(h[:,None]))**2)
            bounds=np.full((42,8),np.nan);sp(t.ctypes.data,bounds.ctypes.data)
            base=labels(C);cap=ranges(C);count=np.zeros(232,dtype='i8');amount=np.zeros(232)
            f(*(a.ctypes.data for a in (base,W,cap,floor,count,amount)),1000000,0,42,opp.ctypes.data if len(W)>1561 else None,int(len(W)==2695))
            w=[mp.mpf(int(a))/scale for a in W]
            rk=[0,11,17,22,26,30,34]
            Z=[]
            for e in C.E:
                i=int(I[e]);j=int(J[e])
                Z.append([sum(w[23*a+i]*w[23*a+j] for a in range(rk[k],rk[k+1])) for k in range(6)])
            for row,vs in enumerate(C.F):
                def charge(s):
                    D=mp.sqrt(1+2*mp.fprod(s)-sum(x*x for x in s));res=mp.mpf(0)
                    for k,i in enumerate(vs):
                        e=int(C.edgeids[row,k]);x=s[k];y=s[(k+1)%3];z=s[(k+2)%3]
                        angle=mp.acos((x-y*z)/mp.sqrt((1-y*y)*(1-z*z)))
                        res+=w[782+i]*(angle-2*mp.pi/int(C.d[i]))+.5/mp.sqrt(2-2*x)
                        a,b=1,x;c,d=1,(100*x-56)/26
                        for j in range(1,7):
                            res-=Z[e][j-1]*b
                            res+=int(C.sign[row,k])*d*w[1183+6*e+j-1]
                            a,b=b,((2*j+1)*x*b-j*a)/(j+1)
                            c,d=d,2*((100*x-56)/26)*d-c
                        q=0
                        for j,kn in enumerate((8080,8080,4700,5100,5600,6300)):
                            q+=w[805+6*e+j]*max(0,(kn-10000*x)/(kn-3122))**(4 if j==1 else 2)
                        res-=q*(1+x-y-z)/D
                        if len(w)>1561:
                            A,B,H=w[1561+3*e:1564+3*e]
                            g=min(1,max(0,(69-100*x)/24));g=g*g*(3-2*g)
                            res+=g*(A*((y+z)/mp.sqrt(2+2*x)-mp.mpf('.75'))-H/2)+(1-g)*B*(D/mp.sqrt(1-x*x)-mp.mpf('.6'))
                        if len(w)>1750:
                            a=w[1813+3*row+k]+(2*mp.pi-sum(w[1813+j] for j in np.flatnonzero(C.F.ravel()==i)))/int(C.d[i])
                            Y=angle-a;X=y-w[1750+C.edgeids[row,(k+1)%3]];A=z-w[1750+C.edgeids[row,(k+2)%3]]
                            h=w[1939+6*(3*row+k):1945+6*(3*row+k)]
                            res-=sum(x*y for x,y in zip(h,(Y*Y,X*X,A*A,2*X*A,2*Y*X,2*Y*A)))
                    return res
                s=list(map(mp.mpf,t[row]))
                values=[charge(s)]+[mp.diff(lambda z:charge(s[:k]+[z]+s[k+1:]),s[k]) for k in range(3)]
                for k,v in enumerate(values):assert float(bounds[row,2*k])<=v<=float(bounds[row,2*k+1]),(idx,row,k,v,bounds[row])
            print(idx,'42 values and 126 derivatives enclosed',flush=True)
if __name__=='__main__':run()
